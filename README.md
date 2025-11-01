# Alien Jump — README (Português / English)

## Português

Alien Jump é um jogo simples feito com Pygame Zero.

### Visão geral

Um platformer onde você controla um alien, evita inimigos e aumenta a pontuação. O código principal está em `alien_jump.py` e os assets (imagens, música e efeitos) estão nas pastas `images/`, `music/` e `sounds/`.

### Estrutura do projeto

- `alien_jump.py` — código principal (Pygame Zero)
- `music/` — arquivos de música (ex.: `bg_music.ogg`)
- `sounds/` — efeitos sonoros
- `images/` — sprites e outros gráficos
- `test_audio.py` — script para testar reprodução de áudio via Pygame

### Requisitos

- Python 3.8+ (recomendado 3.10+)
- pip
- `pgzero` e `pygame` (instale via pip)

Instalação (Python):

```bash
pip install pgzero pygame
```

No Linux, suporte a OGG/MP3 depende de bibliotecas do sistema (SDL2 / SDL_mixer e codecs). Em distros baseadas no Debian/Ubuntu, instale:

```bash
sudo apt update
sudo apt install libsdl2-2.0-0 libsdl2-mixer-2.0-0 libvorbisfile3
```

### Como rodar

Rode o jogo com `pgzrun` (recomendado):

```bash
pgzrun alien_jump.py
```

Não execute com `python alien_jump.py` — o runtime do Pygame Zero é iniciado corretamente via `pgzrun`.

### Controle de áudio no jogo

- No menu principal há o botão "MUSIC" para ligar/desligar a música de fundo.
- Há também um botão "SOUNDS" para ligar/desligar os efeitos.

Se a música não tocar, verifique o terminal (o código tenta imprimir exceções ao tocar música) e tente alternar o botão MUSIC.

## English

Alien Jump is a simple Pygame Zero game.

### Overview

You control an alien, avoid enemies, and score points. The main script is `alien_jump.py` and assets live in `images/`, `music/`, and `sounds/`.

### Project structure

- `alien_jump.py` — main game code (Pygame Zero)
- `music/` — background music files (e.g. `bg_music.ogg`)
- `sounds/` — sound effects
- `images/` — sprites and graphics
- `test_audio.py` — small script to test audio playback with Pygame

### Requirements

- Python 3.8+ (3.10+ recommended)
- pip
- `pgzero` and `pygame` (install via pip)

Install (Python):

```bash
pip install pgzero pygame
```

### How to run

Run the game with `pgzrun` (recommended):

```bash
pgzrun alien_jump.py
```

Do not run `python alien_jump.py` directly — use `pgzrun` to start the Pygame Zero runtime.

### Audio controls in-game

- The main menu has a "MUSIC" button to toggle background music.
- A "SOUNDS" button toggles sound effects.

If music does not play, check the terminal (the code prints exceptions when attempting playback) and try toggling the MUSIC button.

### Quick tweak

To make music start by default, set in `alien_jump.py`:

```python
music_enabled = True
```

But keeping the menu toggle is recommended for user control.

---