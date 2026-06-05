# Snake Game

Classic Snake game built with Python and Pygame.

## How to Play

- **Arrow keys** — control snake direction
- **P** — pause/unpause
- **ESC** — quit to menu
- Eat red food to grow and score points
- Every 5 points the speed increases
- Don't hit the walls or yourself!

## Requirements

- Python 3.8+
- pygame

```bash
pip install pygame
```

## Run from source

```bash
python snake_game.py
```

## Build .exe

```bash
pip install pyinstaller
pyinstaller --onefile --windowed snake_game.py
```

The executable will be in the `dist/` folder.
