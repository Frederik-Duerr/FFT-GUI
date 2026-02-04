import numpy as np
import matplotlib.pyplot as plt

def continiuos_discret_time_signal(a1, a2, a3, f_s, t_, f1, f2, f3, phase_1, phase_2, phase_3):
    # Continuous Time
    t = np.linspace(0, t_, 10000)

    # Diskrete Zeit
    t_discrete = np.arange(0, t_, 1 / f_s)

    # Frequenzen und Parameter
    frequencies = [(f1, a1, phase_1), (f2, a2, phase_2), (f3, a3, phase_3)]

    # Erstellen der Subplots in einer Figur
    fig, axes = plt.subplots(3, 1, figsize=(12, 18))  # Größeres Fenster für mehr Platz

    # Iteration über die Frequenzen und zugehörige Achsen
    for ax, (f, a, phase) in zip(axes, frequencies):
        # Berechnung des Signals
        x_cont = a * np.sin(2 * np.pi * f * t + phase)
        x_discrete = a * np.sin(2 * np.pi * f * t_discrete + phase)

        # Plotten des kontinuierlichen Signals
        ax.plot(t, x_cont, label=f"Continuous Signal (f={f} Hz)", color="red")

        # Plotten des diskreten Signals
        ax.scatter(t_discrete, x_discrete, label=f"Discrete Signal (f_s={f_s} Hz)", color="blue")
        ax.vlines(t_discrete, 0, x_discrete, color="gray", linestyle="dashed", alpha=0.6)

        # Achsenbeschriftung und Titel
        ax.set_xlabel("Time [s]")
        ax.set_ylabel("Amplitude")
        ax.set_title(f"Signal for f={f} Hz")
        ax.grid(True)
        ax.legend(loc='lower right', bbox_to_anchor=(1, 1.15), borderaxespad=0, bbox_transform=ax.transAxes,fontsize="small")

    # Zusätzlicher Abstand zwischen den Subplots
    plt.subplots_adjust(hspace=0.8)  # Vergrößert den vertikalen Abstand zwischen den Subplots

    # Layout anpassen und anzeigen
    plt.show()
