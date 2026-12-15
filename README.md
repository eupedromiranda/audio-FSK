# Teste de Audio FSK (Transmissao e Recepcao)

Scripts minimos em Python para testar a transmissao e a deteccao de frequencias sonoras entre computadores usando alto-falante e microfone.

## Arquivos

- tocar_tom.py: gera e reproduz um tom senoidal de 1200 Hz por 1 segundo.
- ouvir_freq.py: grava o audio do microfone por 1 segundo e calcula a frequencia dominante usando FFT.

## Requisitos

- Python 3
- Bibliotecas Python: numpy e sounddevice
- No Linux (Debian/Ubuntu), pode ser necessario ter o PortAudio instalado:

    sudo apt install libportaudio2

Instalacao das dependencias Python:

    pip install numpy sounddevice

(Em sistemas Linux com protecao PEP 668, use um ambiente virtual venv ou --break-system-packages.)

## Como usar

1. Em um computador (ou terminal), inicie a escuta:

    python3 ouvir_freq.py

2. Em outro computador (ou logo em seguida), reproduza o som:

    python3 tocar_tom.py

3. Verifique no terminal do receptor se a frequencia detectada fica proxima de 1200.0 Hz.# audio-FSK
prototipo de comunicador via audio entre dois dispositivos sem a dependencia de rede ou similares, utilizando python
