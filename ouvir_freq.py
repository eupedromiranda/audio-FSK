import numpy as np
import sounddevice as sd

fs = 44100
duracao = 1.0

print("Gravando por 1 segundo...")
audio = sd.rec(int(fs * duracao), samplerate=fs, channels=1, dtype="float64")
sd.wait()

sinal = audio.flatten()
espectro = np.abs(np.fft.rfft(sinal))
freqs = np.fft.rfftfreq(len(sinal), 1 / fs)

pico_freq = freqs[np.argmax(espectro)]
print(f"Frequência dominante detectada: {pico_freq:.1f} Hz")
