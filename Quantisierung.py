import numpy as np
import matplotlib.pyplot as plt

def quantifisierung(a1, a2, a3, f_s, t_, f1, f2, f3, phase_1, phase_2, phase_3):
    t = np.linspace(0, t_, 10000)  # Continuous time

    # Analog Signale
    signal1 = a1 * np.sin(2 * np.pi * f1 * t + phase_1)
    signal2 = a2 * 0.5 * np.sin(2 * np.pi * f2 * t + phase_2)
    signal3 = a3 * 0.25 * np.sin(2 * np.pi * f3 * t + phase_3)
    combined_analog_signal = signal1 + signal2 + signal3

    # Abtastung (Discrete Signale)
    t_sampled = np.linspace(0, t_, int(f_s * t_))  # Discrete time

    signal1_sampled = a1 * np.sin(2 * np.pi * f1 * t_sampled + phase_1)
    signal2_sampled = a2 * 0.5 * np.sin(2 * np.pi * f2 * t_sampled + phase_2)
    signal3_sampled = a3 * 0.25 * np.sin(2 * np.pi * f3 * t_sampled + phase_3)
    combined_discret_signal = signal1_sampled + signal2_sampled + signal3_sampled

    # Quantisierung
    levels = 16  # Anzahl der Quantisierungsstufen
    signal_min = -1
    signal_max = 1
    step_size = (signal_max - signal_min) / levels  # Quantisierungsschritt
    quantized_signal = np.round(combined_discret_signal / step_size) * step_size  # Quantisierung

    # Visualisierung
    plt.figure(figsize=(12, 8))

    # Originales analoges Signal
    plt.plot(t, combined_analog_signal, label="Analoges Signal", linewidth=2)

    # Abtastpunkte
    plt.stem(t_sampled, combined_discret_signal, linefmt='C1-', markerfmt='C1o', basefmt='k-', label="Abtastpunkte")

    # Quantisierte Werte
    plt.stem(t_sampled, quantized_signal, linefmt='C2--', markerfmt='C2s', basefmt='k-', label="Quantisierte Werte")

    # Achsenbeschriftungen und Legende
    plt.xlabel("Zeit (s)")
    plt.ylabel("Amplitude")
    plt.title("Analoges Signal mit 3 Frequenzen, Abtastung und Quantisierung")
    plt.legend()
    plt.grid(True)
    plt.show()
