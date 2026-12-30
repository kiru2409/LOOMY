# Loomy

&#x20;**Loom Fault Classifier from Vibration Data**

## Overview

A loom breakdown can spoil a warp beam. This  internship project (Tantuvi Textiles is fictional) tests whether vibration can give early warning.

**Objective:** classify `normal`, `bearing\_wear`, `belt\_slip` and `misalignment`, and estimate performance on unseen looms.

## Dataset

Synthetic 2-second recordings from 24 looms: 201 usable (124 normal, 29 misalignment, 27 bearing wear, 21 belt slip) and 6 unlabelled. Raw data is [not included](data/README.md).

## Method

Python, NumPy, pandas, scikit-learn, Matplotlib.

Load → clean → standardise labels → extract features → train → evaluate → predict.

**Features:** RMS, peak, crest factor, kurtosis, running speed, spectral centroid, four band energies, twice-speed ratio, high-frequency envelope kurtosis.

**Model:** random forest, 300 trees, seed 42. [Details](docs/methodology.md).

## Results

|Evaluation|Macro-F1 (mean ± std)|
|-|-|
|Baseline (grouped folds)|0.190 ± 0.010|
|Scheme A: shuffled 5-fold|0.955 ± 0.042|
|Scheme B: 4-fold by loom|0.950 ± 0.042|

Three-feature certificate model: accuracy 0.756 on a 20% test set.

!\[Scheme B confusion matrix](reports/figures/confusion\_matrix\_scheme\_b.png)

!\[Waveforms and spectra](reports/figures/waveforms\_and\_spectra.png)

!\[Feature importance](reports/figures/feature\_importance.png)

## Findings

* **Running speed** matters most: slip slows the loom; misalignment doubles the dominant frequency.
* **500-1000 Hz energy** is second: bearing defects cause sharp bursts.
* **Twice-speed ratio** ranks third but adds little.
* Some bearing wear and belt slip is called normal.
* Scheme B is the one to trust, since new looms are unseen. The A/B gap is tiny here; other loom groupings gave 0.84-0.95.

## Limitations and next steps

Data is synthetic; the model is **not validated on real machinery**. Only five looms show belt slip. Next: collect real, varied recordings, test unseen machines, and try each loom's healthy speed as a baseline.

## Deliverables

[Notebook](notebooks/loom_vibration_starter.ipynb) · [Features](outputs/features.csv) · [Cleaning log](outputs/cleaning_log.md) · [Predictions](outputs/uninspected_predictions.csv) · [Error review](outputs/error_review.md)

## Reproduce

Python 3.12; add the data to `data/`, then:

```bash
pip install -r requirements.txt
python -m tests.test\_features
jupyter nbconvert --to notebook --execute --inplace notebooks/loom\_vibration\_starter.ipynb
```

## Structure

```
notebooks/  src/  tests/  data/  outputs/  reports/figures/  docs/
```

## Author

kiruthika kuppusamy


