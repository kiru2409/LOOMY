"""Reading the log sheet and the WAV recordings."""
import csv
import os
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LOG_NAME = 'loom_recordings_sep2026.csv'
COUNTS_PER_G = 4096  # from the logger's field notes: 4096 counts = 1 g


def find_data_dir():
    """Return the folder holding the log sheet: $LOOM_KIT if set, else data/."""
    folder = Path(os.environ.get('LOOM_KIT') or ROOT / 'data')
    if not (folder / LOG_NAME).exists():
        raise FileNotFoundError(f'{LOG_NAME} not found. Copy it and wav/ into data/ (see data/README.md).')
    return folder


def read_log(folder):
    with open(Path(folder) / LOG_NAME, encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


def read_counts(path):
    """Raw signed 16-bit counts and the sample rate from the WAV header."""
    with wave.open(str(path), 'rb') as w:
        if w.getnchannels() != 1 or w.getsampwidth() != 2:
            raise ValueError(f'{Path(path).name}: expected mono 16-bit audio')
        fs = w.getframerate()
        raw = w.readframes(w.getnframes())
    return np.frombuffer(raw, dtype='<i2'), fs


def load_recording(path):
    """Signal in g and the sample rate. The rate is never assumed."""
    counts, fs = read_counts(path)
    return counts.astype(float) / COUNTS_PER_G, fs
