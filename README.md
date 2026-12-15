# Teste de Áudio FSK — Prova de Conceito (PoC)

Scripts mínimos em Python para validar a transmissão e a detecção de frequências sonoras entre computadores usando alto-falante e microfone, como base para um sistema de comunicação acústica offline (modulação FSK).

## Status do Projeto

**Prova de Conceito (v0.1 — Validada):** esta etapa confirma que o hardware e as bibliotecas conseguem emitir um tom puro e identificar sua frequência dominante via FFT. Ainda não implementa transmissão de bits ou mensagens de texto.

## Arquivos

- tocar_tom.py: gera e reproduz um tom senoidal de 1200 Hz por 1 segundo.
- ouvir_freq.py: grava o áudio do microfone por 1 segundo e calcula a frequência dominante usando FFT (numpy.fft).

## Requisitos

- Python 3
- Bibliotecas Python: numpy e sounddevice
- No Linux (Debian/Ubuntu), pode ser necessário ter o PortAudio instalado:

    sudo apt install libportaudio2

Instalação das dependências Python:

    pip install numpy sounddevice

(Em sistemas Linux com proteção PEP 668, use um ambiente virtual venv ou --break-system-packages.)

## Como usar

1. Em um computador (ou terminal), inicie a escuta:

    python3 ouvir_freq.py

2. Em outro computador (ou logo em seguida), reproduza o som:

    python3 tocar_tom.py

3. Verifique no terminal do receptor se a frequência detectada fica próxima de 1200.0 Hz.

## Limitações Conhecidas

- Sensível a ruído ambiente, eco e volume do alto-falante.
- Janela fixa de captura de 1 segundo, sem sincronização de início/fim de transmissão.

## Próximos Passos

- Validar detecção alternada entre duas frequências (1200 Hz para bit 0 e 2200 Hz para bit 1).
- Definir cabeçalho de sincronização e taxa de transmissão (baud rate).
- Codificar e decodificar texto em binário.
- Avaliar portabilidade para navegador (Web Audio API) ou empacotamento multiplataforma.
