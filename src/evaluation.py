"""Plots, confusion matrices and feature importance. Figures go to reports/figures/."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix

from src.data_loader import ROOT, load_recording
from src.model_training import SEED, make_model
from src.preprocessing import CLASSES

FIGURES = ROOT / 'reports' / 'figures'


def save_and_show(name):
    FIGURES.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(FIGURES / f'{name}.png', dpi=130, bbox_inches='tight', facecolor='white')
    plt.show()


def show_confusion(y, predicted, title, name):
    cm = confusion_matrix(y, predicted, labels=CLASSES)
    ConfusionMatrixDisplay(cm, display_labels=CLASSES).plot(cmap='Blues', xticks_rotation=30, colorbar=False)
    plt.title(title)
    save_and_show(name)
    print(pd.DataFrame(cm, index=[f'true {c}' for c in CLASSES], columns=CLASSES).to_string())
    pairs = {(a, b): cm[i, j] + cm[j, i] for i, a in enumerate(CLASSES) for j, b in enumerate(CLASSES) if i < j}
    print('\nMost confused pairs (errors in both directions):')
    for (a, b), n in sorted(pairs.items(), key=lambda kv: -kv[1])[:3]:
        print(f'  {a} <-> {b}: {n}')


def plot_recording(x, fs, title='', ax=None):
    """Waveform and magnitude spectrum (the starter notebook's helper)."""
    if ax is None:
        _, ax = plt.subplots(1, 2, figsize=(12, 3))
    t = np.arange(len(x)) / fs
    spec = np.abs(np.fft.rfft(x * np.hanning(len(x))))
    freqs = np.fft.rfftfreq(len(x), d=1 / fs)
    ax[0].plot(t, x, lw=0.6)
    ax[0].set(xlabel='time (s)', ylabel='acceleration (g)', title=title)
    ax[1].plot(freqs, spec, lw=0.6)
    ax[1].set(xlabel='frequency (Hz)', ylabel='magnitude', xlim=(0, 1000), title=title)


def _first_of_each_class(df, folder):
    for label in CLASSES:
        row = df[df.label == label].iloc[0]
        x, fs = load_recording(folder / row.file)
        yield label, row, x, fs


def plot_class_examples(df, folder):
    _, axes = plt.subplots(4, 2, figsize=(13, 11))
    for ax, (label, row, x, fs) in zip(axes, _first_of_each_class(df, folder)):
        plot_recording(x, fs, f'{label}: {row.recording_id}, {fs} Hz', ax)
    save_and_show('waveforms_and_spectra')


def plot_low_frequency(df, folder):
    _, axes = plt.subplots(4, 1, figsize=(11, 8), sharex=True)
    for ax, (label, row, x, fs) in zip(axes, _first_of_each_class(df, folder)):
        f = np.fft.rfftfreq(len(x), 1 / fs)
        ax.plot(f, np.abs(np.fft.rfft((x - x.mean()) * np.hanning(len(x)))) * 4 / len(x))
        for v in (10, 20):
            ax.axvline(v, color='grey', ls=':', lw=1)
        ax.set(title=f'{label}: {row.recording_id}', ylabel='amplitude (g)', xlim=(0, 60))
    axes[-1].set_xlabel('frequency (Hz)')
    save_and_show('low_frequency_spectra')


def feature_importance(X, y, folds):
    """Permutation importance on held-out folds, with impurity importance for comparison."""
    perm = np.zeros(X.shape[1])
    impurity = np.zeros(X.shape[1])
    for train, test in folds:
        model = make_model().fit(X.iloc[train], y.iloc[train])
        impurity += model.feature_importances_ / len(folds)
        perm += permutation_importance(model, X.iloc[test], y.iloc[test], scoring='f1_macro',
                                       n_repeats=20, random_state=SEED).importances_mean / len(folds)
    table = pd.DataFrame({'permutation_drop_F1': perm, 'impurity': impurity}, index=X.columns)
    return table.sort_values('permutation_drop_F1', ascending=False)


def plot_importance(table):
    table.permutation_drop_F1[::-1].plot.barh(figsize=(8, 5))
    plt.title('Permutation importance on held-out looms')
    plt.xlabel('drop in macro-F1')
    save_and_show('feature_importance')


def review_grid(rows, folder, predicted, confidence):
    _, ax = plt.subplots(len(rows), 4, figsize=(16, 2.1 * len(rows)), squeeze=False)
    for axes, (i, r) in zip(ax, rows.iterrows()):
        x, fs = load_recording(folder / r.file)
        t = np.arange(len(x)) / fs
        f = np.fft.rfftfreq(len(x), 1 / fs)
        s = np.abs(np.fft.rfft((x - x.mean()) * np.hanning(len(x)))) * 4 / len(x)
        axes[0].plot(t, x, lw=0.4)
        axes[0].set_title(f'{r.recording_id} true={r.label}', fontsize=9)
        axes[1].plot(t, x, lw=0.6)
        axes[1].set_xlim(0.5, 0.8)
        axes[1].set_title(f'pred={predicted[i]} ({confidence[i]:.2f})', fontsize=9)
        axes[2].plot(f, s, lw=0.8)
        axes[2].set_xlim(0, 60)
        for v in (10, 20):
            axes[2].axvline(v, ls=':', c='grey')
        axes[3].semilogy(f, s + 1e-6, lw=0.5)
        axes[3].set(xlim=(0, 1000), ylim=(1e-4, 1))
    plt.tight_layout()
    plt.show()
