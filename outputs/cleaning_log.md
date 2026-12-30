# Cleaning log

Rules from the field notes, applied in order. The WAV files were not changed.

## Summary

| Item | Count |
|---|---|
| log rows | 224 |
| WAV files | 223 |
| unlisted WAV files (rule 1) | 1 |
| rows removed by rule 2 | 2 |
| rows removed by rule 3 | 6 |
| rows removed by rule 4 | 6 |
| rows removed by rule 5 | 4 |
| rows removed by rule 6 | 5 |
| usable labelled recordings | 201 |
| unlabelled, to predict | 6 |

## Rule 1: files ignored (no log row)

- `wav/lv_0225.wav`

## Rule 2: WAV file missing

| recording_id | reason |
|---|---|
| LV-0223 | file wav/lv_0223.wav does not exist |
| LV-0224 | file wav/lv_0224.wav does not exist |

## Rule 3: exact duplicate

| recording_id | reason |
|---|---|
| LV-0217 | byte-identical copy of LV-0156 (kept) |
| LV-0218 | byte-identical copy of LV-0163 (kept) |
| LV-0219 | byte-identical copy of LV-0003 (kept) |
| LV-0220 | byte-identical copy of LV-0126 (kept) |
| LV-0221 | byte-identical copy of LV-0017 (kept) |
| LV-0222 | byte-identical copy of LV-0132 (kept) |

## Rule 4: no label

| recording_id | reason |
|---|---|
| LV-0006 | no condition typed in (predicted in uninspected_predictions.csv) |
| LV-0008 | no condition typed in (predicted in uninspected_predictions.csv) |
| LV-0052 | no condition typed in (predicted in uninspected_predictions.csv) |
| LV-0058 | no condition typed in (predicted in uninspected_predictions.csv) |
| LV-0104 | no condition typed in (predicted in uninspected_predictions.csv) |
| LV-0180 | no condition typed in (predicted in uninspected_predictions.csv) |

## Rule 5: sensor disconnected

| recording_id | reason |
|---|---|
| LV-0009 | flat signal, std = 0.00034 g (< 0.01 g) |
| LV-0141 | flat signal, std = 0.00035 g (< 0.01 g) |
| LV-0166 | flat signal, std = 0.00035 g (< 0.01 g) |
| LV-0184 | flat signal, std = 0.00035 g (< 0.01 g) |

## Rule 6: sensor saturated

| recording_id | reason |
|---|---|
| LV-0046 | saturated, 16 consecutive samples at the 16-bit limit |
| LV-0076 | saturated, 18 consecutive samples at the 16-bit limit |
| LV-0121 | saturated, 16 consecutive samples at the 16-bit limit |
| LV-0136 | saturated, 32 consecutive samples at the 16-bit limit |
| LV-0176 | saturated, 16 consecutive samples at the 16-bit limit |

## Fixes

### Label spellings mapped (all log rows with a label)

| technician_label (quoted to show spaces) | mapped to | rows |
|---|---|---|
| `'BRG WEAR'` | bearing_wear | 5 |
| `'Bearing Wear'` | bearing_wear | 7 |
| `'bearing wear'` | bearing_wear | 2 |
| `'bearing-wear'` | bearing_wear | 5 |
| `'bearing_wear'` | bearing_wear | 11 |
| `'Belt Slip'` | belt_slip | 4 |
| `'belt slip'` | belt_slip | 4 |
| `'belt slipping'` | belt_slip | 8 |
| `'belt_slip'` | belt_slip | 7 |
| `'Misalignment'` | misalignment | 5 |
| `'mis-alignment'` | misalignment | 9 |
| `'misaligned'` | misalignment | 8 |
| `'misalignment'` | misalignment | 9 |
| `'NORMAL '` | normal | 15 |
| `'Normal'` | normal | 26 |
| `'normal'` | normal | 73 |
| `'ok - normal'` | normal | 20 |

### Retained recordings whose label was changed (110)

| recording_id | original | fixed |
|---|---|---|
| LV-0001 | `'ok - normal'` | normal |
| LV-0002 | `'ok - normal'` | normal |
| LV-0003 | `'Normal'` | normal |
| LV-0005 | `'Normal'` | normal |
| LV-0007 | `'Misalignment'` | misalignment |
| LV-0010 | `'ok - normal'` | normal |
| LV-0011 | `'ok - normal'` | normal |
| LV-0012 | `'mis-alignment'` | misalignment |
| LV-0015 | `'ok - normal'` | normal |
| LV-0017 | `'Normal'` | normal |
| LV-0019 | `'Normal'` | normal |
| LV-0020 | `'Belt Slip'` | belt_slip |
| LV-0021 | `'Normal'` | normal |
| LV-0022 | `'Normal'` | normal |
| LV-0023 | `'Misalignment'` | misalignment |
| LV-0024 | `'Normal'` | normal |
| LV-0026 | `'misaligned'` | misalignment |
| LV-0029 | `'mis-alignment'` | misalignment |
| LV-0033 | `'NORMAL '` | normal |
| LV-0037 | `'misaligned'` | misalignment |
| LV-0041 | `'ok - normal'` | normal |
| LV-0050 | `'misaligned'` | misalignment |
| LV-0051 | `'NORMAL '` | normal |
| LV-0054 | `'Normal'` | normal |
| LV-0055 | `'misaligned'` | misalignment |
| LV-0056 | `'Normal'` | normal |
| LV-0057 | `'NORMAL '` | normal |
| LV-0060 | `'Normal'` | normal |
| LV-0062 | `'Normal'` | normal |
| LV-0064 | `'misaligned'` | misalignment |
| LV-0065 | `'Normal'` | normal |
| LV-0066 | `'belt slipping'` | belt_slip |
| LV-0067 | `'mis-alignment'` | misalignment |
| LV-0070 | `'ok - normal'` | normal |
| LV-0071 | `'NORMAL '` | normal |
| LV-0072 | `'Normal'` | normal |
| LV-0079 | `'Misalignment'` | misalignment |
| LV-0080 | `'NORMAL '` | normal |
| LV-0081 | `'NORMAL '` | normal |
| LV-0082 | `'NORMAL '` | normal |
| LV-0083 | `'bearing-wear'` | bearing_wear |
| LV-0085 | `'misaligned'` | misalignment |
| LV-0087 | `'belt slip'` | belt_slip |
| LV-0089 | `'misaligned'` | misalignment |
| LV-0090 | `'mis-alignment'` | misalignment |
| LV-0093 | `'Normal'` | normal |
| LV-0094 | `'Normal'` | normal |
| LV-0096 | `'belt slip'` | belt_slip |
| LV-0097 | `'mis-alignment'` | misalignment |
| LV-0099 | `'ok - normal'` | normal |
| LV-0101 | `'Normal'` | normal |
| LV-0102 | `'NORMAL '` | normal |
| LV-0105 | `'Normal'` | normal |
| LV-0106 | `'Bearing Wear'` | bearing_wear |
| LV-0107 | `'misaligned'` | misalignment |
| LV-0108 | `'mis-alignment'` | misalignment |
| LV-0109 | `'belt slip'` | belt_slip |
| LV-0110 | `'ok - normal'` | normal |
| LV-0111 | `'belt slipping'` | belt_slip |
| LV-0112 | `'Bearing Wear'` | bearing_wear |
| LV-0114 | `'Bearing Wear'` | bearing_wear |
| LV-0120 | `'NORMAL '` | normal |
| LV-0122 | `'bearing-wear'` | bearing_wear |
| LV-0126 | `'mis-alignment'` | misalignment |
| LV-0128 | `'bearing-wear'` | bearing_wear |
| LV-0129 | `'belt slipping'` | belt_slip |
| LV-0131 | `'Normal'` | normal |
| LV-0132 | `'Bearing Wear'` | bearing_wear |
| LV-0134 | `'belt slipping'` | belt_slip |
| LV-0135 | `'Belt Slip'` | belt_slip |
| LV-0137 | `'NORMAL '` | normal |
| LV-0138 | `'mis-alignment'` | misalignment |
| LV-0139 | `'BRG WEAR'` | bearing_wear |
| LV-0142 | `'ok - normal'` | normal |
| LV-0144 | `'mis-alignment'` | misalignment |
| LV-0145 | `'bearing-wear'` | bearing_wear |
| LV-0147 | `'bearing wear'` | bearing_wear |
| LV-0150 | `'Normal'` | normal |
| LV-0152 | `'NORMAL '` | normal |
| LV-0155 | `'Normal'` | normal |
| LV-0156 | `'Belt Slip'` | belt_slip |
| LV-0158 | `'ok - normal'` | normal |
| LV-0159 | `'NORMAL '` | normal |
| LV-0161 | `'NORMAL '` | normal |
| LV-0163 | `'BRG WEAR'` | bearing_wear |
| LV-0168 | `'bearing-wear'` | bearing_wear |
| LV-0169 | `'ok - normal'` | normal |
| LV-0172 | `'Normal'` | normal |
| LV-0174 | `'ok - normal'` | normal |
| LV-0175 | `'BRG WEAR'` | bearing_wear |
| LV-0177 | `'belt slipping'` | belt_slip |
| LV-0178 | `'NORMAL '` | normal |
| LV-0179 | `'BRG WEAR'` | bearing_wear |
| LV-0183 | `'NORMAL '` | normal |
| LV-0186 | `'Normal'` | normal |
| LV-0189 | `'ok - normal'` | normal |
| LV-0190 | `'belt slipping'` | belt_slip |
| LV-0191 | `'ok - normal'` | normal |
| LV-0193 | `'bearing wear'` | bearing_wear |
| LV-0196 | `'belt slipping'` | belt_slip |
| LV-0200 | `'ok - normal'` | normal |
| LV-0202 | `'ok - normal'` | normal |
| LV-0203 | `'BRG WEAR'` | bearing_wear |
| LV-0204 | `'Bearing Wear'` | bearing_wear |
| LV-0205 | `'ok - normal'` | normal |
| LV-0207 | `'belt slip'` | belt_slip |
| LV-0208 | `'ok - normal'` | normal |
| LV-0214 | `'Normal'` | normal |
| LV-0215 | `'Bearing Wear'` | bearing_wear |
| LV-0216 | `'Bearing Wear'` | bearing_wear |

### Loader fix

The starter loader assumed 2000 Hz. 35 usable recordings (all Hall C) are 4000 Hz; the rate is now read from each WAV header.

### Not changed

Log dates use mixed formats. Dates and the `note` column are never used as model inputs.
