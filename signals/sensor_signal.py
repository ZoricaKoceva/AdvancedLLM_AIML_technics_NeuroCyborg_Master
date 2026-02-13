import numpy as np

"""
Симулира биолошки сигнал (EEG/EMG)
"""

def simulate_neural_signal(duration=2.0, fs=250):
    t = np.linspace(0, duration, int(fs * duration))

    # комбинација од фреквенции (алфа + бета ритам)
    signal = (
            0.6 * np.sin(2 * np.pi * 10 * t) +  # alpha
            0.4 * np.sin(2 * np.pi * 20 * t) +  # beta
            0.2 * np.random.randn(len(t))  # шум
    )
    return signal, fs

def extract_features(signal):
    features = {
        "mean": float(np.mean(signal)),
        "std": float(np.std(signal)),
        "max": float(np.max(signal)),
        "min": float(np.min(signal)),
        "energy": float(np.sum(signal ** 2))
    }
    return features

# cyborg - LLM signal to text
def signal_to_text(features):
    text = (
        "Сензорскиот неврален сигнал покажува "
        f"просечна вредност {features['mean']:.3f}, "
        f"стандардна девијација {features['std']:.3f}. "
        f"Максималната амплитуда е {features['max']:.3f}, "
        f"а енергијата на сигналот изнесува {features['energy']:.2f}. "
        "Ова може да укажува на активна моторна или когнитивна намера."
    )
    return text
