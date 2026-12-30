"""Label cleaning, the six data-quality rules and the cleaning log."""
import hashlib
import re
from pathlib import Path

import pandas as pd

from src.data_loader import load_recording, read_counts

CLASSES = ['normal', 'bearing_wear', 'belt_slip', 'misalignment']
FLAT_STD_G = 0.01
SATURATION_RUN = 3
LABELS = {'': '', 'normal': 'normal', 'oknormal': 'normal',
          'bearingwear': 'bearing_wear', 'brgwear': 'bearing_wear',
          'beltslip': 'belt_slip', 'beltslipping': 'belt_slip',
          'misalignment': 'misalignment', 'misaligned': 'misalignment'}
RULE_NAMES = {2: 'WAV file missing', 3: 'exact duplicate', 4: 'no label',
              5: 'sensor disconnected', 6: 'sensor saturated'}


def clean_label(text):
    """Map a technician's spelling to one of CLASSES ('' stays empty)."""
    key = re.sub(r'[^a-z]', '', text.lower())
    if key not in LABELS:
        raise ValueError(f'unknown label spelling: {text!r}')
    return LABELS[key]


def header_table(folder, log):
    rows = []
    for path in sorted((Path(folder) / 'wav').glob('*.wav')):
        counts, fs = read_counts(path)
        rows.append({'file': f'wav/{path.name}', 'fs': fs, 'seconds': len(counts) / fs})
    return pd.DataFrame(rows).merge(log[['file', 'hall']], how='left')


def longest_saturated_run(counts):
    best = run = 0
    for hit in (counts == 32767) | (counts == -32768):
        run = run + 1 if hit else 0
        best = max(best, run)
    return best


def apply_rules(log, folder, headers):
    """Apply rules 1-6 in order. Returns (usable, unlabelled, dropped, unlisted, audit)."""
    folder = Path(folder)
    dropped = []

    def drop(frame, mask, rule, reason):
        for _, row in frame[mask].iterrows():
            dropped.append((row.recording_id, rule, reason(row)))
        return frame[~mask].copy()

    unlisted = sorted(set(headers.file) - set(log.file))                       # rule 1
    df = drop(log.sort_values('recording_id'), ~log.file.map(lambda f: (folder / f).exists()), 2,
              lambda r: f'file {r.file} does not exist')
    df['sha'] = df.file.map(lambda f: hashlib.sha256((folder / f).read_bytes()).hexdigest())
    first = df.groupby('sha').recording_id.first()
    if (df.label != df.sha.map(df.groupby('sha').label.first())).any():
        raise ValueError('identical files carry different labels; check the log sheet')
    df = drop(df, df.sha.duplicated(), 3, lambda r: f'byte-identical copy of {first[r.sha]} (kept)')
    unlabelled = df[df.label == ''].copy()
    df = drop(df, df.label == '', 4, lambda r: 'no condition typed in (predicted in uninspected_predictions.csv)')

    def std_g(f):
        return load_recording(folder / f)[0].std()

    def sat_run(f):
        return longest_saturated_run(read_counts(folder / f)[0])

    df['std_g'] = df.file.map(std_g)
    df = drop(df, df.std_g < FLAT_STD_G, 5, lambda r: f'flat signal, std = {r.std_g:.5f} g (< 0.01 g)')
    df['sat_run'] = df.file.map(sat_run)
    df = drop(df, df.sat_run >= SATURATION_RUN, 6,
              lambda r: f'saturated, {r.sat_run} consecutive samples at the 16-bit limit')

    # recordings to be predicted must also be usable signals
    bad = [f for f in unlabelled.file if std_g(f) < FLAT_STD_G or sat_run(f) >= SATURATION_RUN]
    if bad:
        raise ValueError(f'unlabelled recordings fail rule 5 or 6: {bad}')

    df = df.reset_index(drop=True)
    audit = {'log rows': len(log), 'WAV files': len(headers), 'unlisted WAV files (rule 1)': len(unlisted)}
    for rule in range(2, 7):
        audit[f'rows removed by rule {rule}'] = sum(d[1] == rule for d in dropped)
    audit['usable labelled recordings'] = len(df)
    audit['unlabelled, to predict'] = len(unlabelled)
    return df, unlabelled, dropped, unlisted, audit


def write_cleaning_log(path, df, dropped, unlisted, audit, mapping, headers):
    lines = ['# Cleaning log', '', 'Rules from the field notes, applied in order. The WAV files were not changed.', '',
             '## Summary', '', '| Item | Count |', '|---|---|'] + [f'| {k} | {v} |' for k, v in audit.items()]
    lines += ['', '## Rule 1: files ignored (no log row)', ''] + [f'- `{f}`' for f in unlisted]
    for rule, name in RULE_NAMES.items():
        lines += ['', f'## Rule {rule}: {name}', '', '| recording_id | reason |', '|---|---|']
        lines += [f'| {i} | {why} |' for i, r, why in dropped if r == rule]
    lines += ['', '## Fixes', '', '### Label spellings mapped (all log rows with a label)', '',
              '| technician_label (quoted to show spaces) | mapped to | rows |', '|---|---|---|']
    lines += [f"| `'{r.technician_label}'` | {r.label} | {r.rows} |" for r in mapping.itertuples()]
    changed = df[df.technician_label != df.label]
    lines += ['', f'### Retained recordings whose label was changed ({len(changed)})', '',
              '| recording_id | original | fixed |', '|---|---|---|']
    lines += [f"| {r.recording_id} | `'{r.technician_label}'` | {r.label} |" for r in changed.itertuples()]
    n4k = int((df.file.map(headers.set_index('file').fs) == 4000).sum())
    lines += ['', '### Loader fix', '',
              f'The starter loader assumed 2000 Hz. {n4k} usable recordings (all Hall C) are 4000 Hz; '
              'the rate is now read from each WAV header.', '', '### Not changed', '',
              'Log dates use mixed formats. Dates and the `note` column are never used as model inputs.']
    Path(path).write_text('\n'.join(lines) + '\n', encoding='utf-8')
