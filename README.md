# Snake Game

Classic Snake game built in Python + Pygame, with clean architecture.

Built by Pablo aka Padrux.

## How to run

 ```bash 
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
 ```

## Controls
- Arrow Keys / WASD - Move
- R - Restart after Game Over
- Q - Quit

## Structure
- main.py - Entry point, game loop only
- config.py - All settings (size, colors, speed)
- core/ - Game logic (game, snake, food)
- ui/ - Drawing only (renderer)

## What I learned
- Separation of concerns: logic vs drawing vs entry point
- Clean code, comments, PEP8
- venv + requirements.txt + .gitignore