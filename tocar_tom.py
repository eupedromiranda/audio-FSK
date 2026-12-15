import numpy as np
import sounddevice as sd

fs = 44100
duracao = 1.0
freq = 1200

t = np.linspace(0, duracao, int(fs * duracao), endpoint=False)
onda = 0.5 * np.sin(2 * np.pi * freq * t)

print(f"Tocando {freq} Hz por {duracao}s...")
sd.play(onda, fs)
sd.wait()
print("Pronto.")
