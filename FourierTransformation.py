from pylab import *
import numpy as np
from scipy.signal import find_peaks

def fourier_transforation(a1, a2, a3, f_s, t, f1, f2, f3, phase_1, phase_2, phase_3):
    # Zeitachse erstellen
    t = np.linspace(0, t, int(f_s * t))  # Zeitachse mit Abtastrate f_s
    fft_len = max(1024, len(t))  # Mindestens 1024 oder die Länge von t

    # Drei Signale erstellen
    signal1 = a1 * np.sin(2 * np.pi * f1 * t + phase_1)
    signal2 = a2 * 0.5 * np.sin(2 * np.pi * f2 * t + phase_2)
    signal3 = a3 * 0.25 * np.sin(2 * np.pi * f3 * t + phase_3)

    # Signale kombinieren
    combined_signal = signal1 + signal2 + signal3
    '''
    #Fensterfunktion 
    window = np.hanning(len(combined_signal))
    combined_signal = combined_signal * window
    '''
    # Niquist-Zonen definieren
    niqu_p = f_s / 2
    niqu_n = -f_s / 2

    # Fourier-Transformation
    fft_result = np.fft.fft(combined_signal,n=fft_len)
    fft_magnitude = np.abs(fft_result) / len(t)  # Normierte Amplitude
    fft_phase = np.angle(fft_result)  # Phasenberechnung
    frequencies = np.fft.fftfreq(fft_len, d=1 / f_s)  # Frequenzachse

    # Positives Spektrum extrahieren
    positive_freq_indices = frequencies > 0
    frequencies = frequencies[positive_freq_indices]
    fft_magnitude = fft_magnitude[positive_freq_indices]
    fft_phase = fft_phase[positive_freq_indices]

 
    # Visualisierung
    plt.figure(figsize=(12, 8))

    # Signal im Zeitbereich
    plt.subplot(3, 1, 1)
    plt.plot(t, combined_signal, label="Combined Signal")
    plt.title("Signal im Zeitbereich")
    plt.xlabel("Zeit (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.legend()

    # Amplitudenspektrum
    plt.subplot(3, 1, 2)
    plt.plot(frequencies, fft_magnitude, color="blue", linewidth=1.5)
    plt.title("Amplitudenspektrum")
    plt.xlabel("Frequenz (Hz)")
    plt.ylabel("Amplitude")
    plt.grid(True)


    # Symmetrisches Frequenzspektrum (-fs/2 bis fs/2)
    X_k = fftshift(np.abs(fft(combined_signal, fft_len)) / (t.size / 2))
    freq = np.linspace(-f_s / 2, f_s / 2, fft_len)

    plt.subplot(3, 1, 3) 
    plt.plot(freq, np.real(X_k)); 
    plt.axvline(x= niqu_p, color="red", linestyle="--")
    plt.axvline(x= niqu_n, color="red", linestyle="--")
   # Dynamische y-Position
    y_min, y_max = plt.ylim()  # Grenzen der y-Achse
    text_y_pos = y_min + 0.05 * (y_max - y_min)  # Etwas oberhalb der unteren Grenze

    # Textbeschriftung
    plt.text(niqu_p, text_y_pos, f'Niquist Phase (fs/2), x= {niqu_p} [Hz]', 
            color="red", ha="center", va="bottom")
    plt.text(niqu_n, text_y_pos, f'Niquist Phase (fs/2), x={-f_s / 2} [Hz]', 
            color="red", ha="center", va="bottom")
    plt.title("Frequency Spectrum")
    plt.ylabel("Amplitude")
    plt.xlabel("Frequenz (Hz)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    
'''
    # Phasenspektrum
    plt.subplot(3, 1, 3)
    plt.stem(frequencies, fft_phase, basefmt=" ")
    plt.title("Phasenspektrum")
    plt.xlabel("Frequenz (Hz)")
    plt.ylabel("Phase (Rad)")
    plt.grid(True)

    plt.tight_layout()
    plt.show()
'''
    


