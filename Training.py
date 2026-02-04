import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import c, pi
from scipy import signal
from matplotlib import cm
from numpy.fft import fft, fftshift

'''
f = 3
omega = 2 * pi * f
t = np.linspace(0, 1, 50)
x = np.sin(omega * t)
plt.plot(t, x)
plt.title("Real-Valued Input Signal - $x(t)$")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.xlim(0, 1)
plt.show()


fftlen = 1024
X = 10 * np.log10(np.abs(fft(x, fftlen)) / (x.size / 2))
omegas = np.linspace(-pi, pi, fftlen)
plt.plot(omegas, fftshift(X))
plt.ylim(-30, 2)
plt.xlabel(r"$\omega$ (rad)")
plt.ylabel("Magnitude (dB)")
plt.title("Frequency Spectrum of Real-Valued Input")
plt.show()


t = np.linspace(0, 1, 50)
x_complex = np.exp(1j * omega * t)
plt.plot(t, np.real(x_complex), label=r"Real Component - $\Re{(x(t))}$")
plt.plot(t, np.imag(x_complex), label=r"Imaginary Component - $\Im{(x(t))}$")
plt.title("Complex-Valued Input Signal - $x(t)$")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.xlim(0, 1)
plt.legend(loc="upper left", bbox_to_anchor=(1, 1.05))
plt.show()


X_complex = 10 * np.log10(np.abs(fft(x_complex, fftlen)) / (x_complex.size))
plt.plot(omegas, fftshift(X_complex))
plt.ylim(-30, 2)
plt.xlabel(r"$\omega$ (rad)")
plt.ylabel("Magnitude (dB)")
plt.title("Frequency Spectrum of Complex-Valued Input")
plt.show()

x_complex_neg = np.exp(-1j * omega * t)  # note the -1j here
X_complex_neg = 10 * np.log10(np.abs(fft(x_complex_neg, fftlen)) / (x_complex_neg.size))
plt.plot(omegas, fftshift(X_complex_neg))
plt.ylim(-30, 2)
plt.xlabel(r"$\omega$ (rad)")
plt.ylabel("Magnitude (dB)")
plt.title("Frequency Spectrum of Negative Complex-Valued Input")
plt.show()

'''


# CHANGE ME
fs = 50  # Hz

fft_len = 1024  # size of fft (bigger -> finer resolution)
stop_time = 3  # s

# freq = np.linspace(-pi, pi, fft_len)  # frequency in radians (-pi -> pi)
freq = np.linspace(-fs / 2, fs / 2, fft_len)  # frequency in Hz (-fs/2 -> fs/2)


def get_signal_and_spectrum(freqs):
    t = np.arange(0, stop_time, 1 / fs)
    x_n = np.sum([np.sin(2 * pi * f * t) for f in freqs], axis=0)  # input signal

    X_k = fftshift(
        np.abs(fft(x_n, fft_len)) / (t.size / 2)
    )  # frequency spectrum of input signal

    # can't plot a complex signal easily on a 2D grid, so just take the real values
    return t, x_n, np.real(X_k)


# CHANGE ME
# Place any number of frequency components in this array (or modify existing) and watch the output change
frequencies = [
    15,  # Hz
    2,  # Hz
]
t, x_n, X_k = get_signal_and_spectrum(frequencies)

fig, axes = plt.subplots(nrows=2, ncols=1, figsize=(16, 10))
axes[0].plot(t, x_n)
axes[0].set_xlabel("Time (s)")
axes[0].set_ylabel("Amplitude")
axes[0].set_title(f"Input Signal with Frequency Components at: {frequencies} Hz")
plt.grid(True)

axes[1].plot(freq, np.real(X_k))
axes[1].set_xlabel(
    "Frequency (Hz or radians - depending on which one you have configured)"
)
axes[1].set_ylabel("Amplitude")
axes[1].set_title("Frequency Spectrum")
axes[1].set_ylim(0, 1.1)
plt.grid(True)
plt.show()  