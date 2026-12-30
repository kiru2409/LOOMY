"""Feature functions checked against signals with known answers.

Run from the repository root:  python -m tests.test_features
"""
import numpy as np

from src.feature_extraction import envelope_kurtosis, spectrum_features, time_features


def run_all():
    for fs in (2000, 4000):
        tt = np.arange(2 * fs) / fs
        s = 0.5 * np.sin(2 * np.pi * 10 * tt)
        a = time_features(s); b = spectrum_features(s, fs)
        assert np.isclose(a['rms_g'], 0.5 / np.sqrt(2)) and np.isclose(a['peak_g'], 0.5)
        assert np.isclose(a['crest_factor'], np.sqrt(2)) and np.isclose(a['kurtosis'], 1.5)
        assert abs(b['running_speed_hz'] - 10) < 0.01 and abs(b['spectral_centroid_hz'] - 10) < 0.01
        assert np.isclose(b['energy_0_50'], 1) and b['energy_50_200'] < 1e-12 and b['twice_running_ratio'] < 0.01
        # off-bin frequency
        assert abs(spectrum_features(np.sin(2 * np.pi * 9.3 * tt), fs)['running_speed_hz'] - 9.3) < 0.05
        # one tone in each upper band
        for freq, key in [(100, 'energy_50_200'), (300, 'energy_200_500'), (700, 'energy_500_1000')]:
            g = spectrum_features(np.sin(2 * np.pi * freq * tt), fs)
            assert np.isclose(g[key], 1) and np.isclose(g['spectral_centroid_hz'], freq)
        # 10 Hz plus half as much 20 Hz
        h = spectrum_features(s + 0.25 * np.sin(2 * np.pi * 20 * tt), fs)
        assert abs(h['twice_running_ratio'] - 0.5) < 0.01
        # steady tone vs short bursts
        steady = np.sin(2 * np.pi * 400 * tt)
        bursts = steady * ((tt % 0.05) < 0.005)
        assert envelope_kurtosis(bursts, fs) > envelope_kurtosis(steady * (1 + 0.3 * np.sin(2 * np.pi * 5 * tt)), fs) + 3
        print(f'fs={fs}: all feature tests passed')


if __name__ == '__main__':
    run_all()
