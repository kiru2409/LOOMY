"""Time-domain and spectrum features of one recording."""
import numpy as np
import pandas as pd

from src.data_loader import load_recording

BASIC = ['rms_g', 'peak_g', 'crest_factor']


def basic_features(x):
    rms = np.sqrt(np.mean(x ** 2))
    peak = np.max(np.abs(x))
    return {'rms_g': rms, 'peak_g': peak, 'crest_factor': peak / rms}


def time_features(x):
    out = basic_features(x)
    d = x - x.mean()
    out['kurtosis'] = np.mean(d ** 4) / np.mean(d ** 2) ** 2          # Pearson: sine = 1.5, Gaussian = 3
    return out


def peak_frequency(x, fs, lo, hi):
    """(frequency, amplitude) of the largest spectral peak in [lo, hi] Hz, with parabolic interpolation."""
    n = len(x)
    mag = np.abs(np.fft.rfft((x - x.mean()) * np.hanning(n)))
    f = np.fft.rfftfreq(n, 1 / fs)
    idx = np.where((f >= lo) & (f <= hi))[0]
    k = idx[np.argmax(mag[idx])]
    a, b, c = np.log(mag[k - 1:k + 2] + 1e-12)
    den = a - 2 * b + c
    shift = np.clip(0.5 * (a - c) / den, -0.5, 0.5) if den else 0.0
    return (k + shift) * fs / n, mag[k]


def envelope_kurtosis(x, fs, lo=200, hi=1000):
    """Kurtosis of the envelope of the band-passed signal (FFT band-pass + analytic signal)."""
    f = np.fft.fftfreq(len(x), 1 / fs)
    X = np.fft.fft(x - x.mean())
    env = np.abs(np.fft.ifft(np.where((f >= lo) & (f <= hi), 2 * X, 0)))
    d = env - env.mean()
    return np.mean(d ** 4) / np.mean(d ** 2) ** 2


def spectrum_features(x, fs):
    f = np.fft.rfftfreq(len(x), 1 / fs)
    power = np.abs(np.fft.rfft(x - x.mean())) ** 2
    if len(x) % 2 == 0:
        power[1:-1] *= 2
    else:
        power[1:] *= 2
    total = power.sum()
    out = {'running_speed_hz': peak_frequency(x, fs, 5, 40)[0],
           'spectral_centroid_hz': np.sum(f * power) / total}
    for lo, hi in [(0, 50), (50, 200), (200, 500), (500, 1000)]:
        band = (f >= lo) & ((f <= hi) if hi == 1000 else (f < hi))
        out[f'energy_{lo}_{hi}'] = power[band].sum() / total
    f1, a1 = peak_frequency(x, fs, 6, 12)
    out['twice_running_ratio'] = peak_frequency(x, fs, 2 * f1 - 1.5, 2 * f1 + 1.5)[1] / a1
    out['hf_envelope_kurtosis'] = envelope_kurtosis(x, fs)
    return out


def all_features(path):
    x, fs = load_recording(path)
    return {'sample_rate_hz': fs, **time_features(x), **spectrum_features(x, fs)}


def build_feature_table(folder, files):
    return pd.DataFrame([all_features(folder / f) for f in files])
