# AGENTS.md — Snake Game

Single-file Pygame snake game. Minimal repo — no tests, no CI, no linter, no config files.

## Setup & run

```bash
pip install pygame
python snake_game.py
```

## Build .exe

```bash
pip install pyinstaller
pyinstaller --onefile --windowed snake_game.py
# output → dist/SnakeGame.exe
```

## Entry point

- `snake_game.py:240` — `if __name__ == "__main__": main()` — the sole module.

## Controls

Arrow keys to steer, **P** to pause, **ESC** to return to menu (or quit from menu).

## Executable path quirk

`snake_game.py:31` — `BASE_DIR` uses `sys._MEIPASS` when frozen (PyInstaller), falls back to `os.path.dirname(__file__)`. This matters only if adding asset files later.

## Notable

- `build/` and `dist/` are PyInstaller build artifacts; `dist/SnakeGame.exe` is a prebuilt binary.
- Speed starts at 10 fps, increases by 2 every 5 points (capped at 25 fps).
- Game grid: 40×30 cells (800×600 px, 20 px cells).
