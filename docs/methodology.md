# Methodology

## Workflow

```mermaid
flowchart LR
  A[WAV files and log sheet] --> B[Load: rate from header, counts / 4096]
  B --> C[Clean: six rules, four labels]
  C --> D[Extract 12 features]
  D --> E[Validate: baseline, shuffled, grouped by loom]
  E --> F[Error review]
  D --> G[Final model on all usable data]
  G --> H[Predict unlabelled recordings]
```

## Cleaning
Rules are applied in order: ignore unlisted files; drop missing files; drop byte-identical copies (keep the earlier ID); set aside unlabelled rows; drop flat signals (standard deviation below 0.01 g); drop saturation (3 or more consecutive samples at the 16-bit limit). See [the cleaning log](../outputs/cleaning_log.md). Code: `src/preprocessing.py`.

## Features
| Feature | Definition or reason |
|---|---|
| rms_g | square root of the mean of x² |
| peak_g | largest absolute value |
| crest_factor | peak / RMS |
| kurtosis | fourth central moment / variance² (sine = 1.5) |
| running_speed_hz | strongest spectral peak, 5-40 Hz, with parabolic interpolation |
| spectral_centroid_hz | power-weighted mean frequency |
| energy_0_50 … energy_500_1000 | band power / total power up to Nyquist |
| twice_running_ratio | amplitude near twice the beat / amplitude of the beat (misalignment) |
| hf_envelope_kurtosis | spikiness of the 200-1000 Hz envelope (bearing bursts) |

The sample rate is not a model input. For 4000 Hz files, energy above 1000 Hz is in the total but in none of the four bands. Tests: `tests/test_features.py`.

## Models
- Certificate model: random forest (default settings, `random_state=42`) on RMS, peak and crest factor; stratified 80/20 split.
- Full model: random forest, 300 trees, `random_state=42`, 12 features.
- Baseline: always predict the most common class.
- Scheme A: `StratifiedKFold`, 5 folds, shuffled, `random_state=42`.
- Scheme B: `GroupKFold`, 4 folds, grouped by loom.

No hyperparameters were tuned.

## Sensitivity to the split
Pooled macro-F1 over five shuffles:

| Features | Shuffled rows | Grouped by loom |
|---|---|---|
| 12 features | 0.960 | 0.835 - 0.950 |
| 3 basic features | 0.616 - 0.651 | 0.447 - 0.497 |

## Errors
Fifteen recordings (6 mistakes and 9 least-certain correct ones) are described in [the error review](../outputs/error_review.md). The group to address first is mild belt slip.
