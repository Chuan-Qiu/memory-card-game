# Memory Card Matching Game

A classic memory card matching game built with Python's `turtle` graphics library. Players flip cards to find matching pairs, race to finish in the fewest moves, and compete for a spot on the persistent leaderboard.

---

## Screenshots

### 1. Enter Your Name
![Name Input](Screenshots/01_name_input.png)

### 2. Choose Difficulty
![Card Count Setup](Screenshots/02_card_count.png)

### 3. Game Board
![Game Board](Screenshots/03_game_board.png)

---

## Features

- **Configurable difficulty** — choose 8, 10, or 12 cards at the start of each game
- **Real-time status bar** — tracks your current move count and matches found
- **Persistent leaderboard** — top 8 scores saved to a local file and displayed each session
- **Input validation** — visual error feedback for invalid card-count input
- **Click-lock mechanism** — prevents race conditions when two cards are selected simultaneously
- **Animated overlays** — GIF animations for card flip, win, and quit events

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| `turtle` | GUI rendering and event handling |
| `os` / `random` | File I/O and card shuffling |

No external dependencies — runs on any machine with Python 3.

---

## Getting Started

**Prerequisites:** Python 3.x

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/memory-card-game.git
cd memory-card-game

# Run the game
python3 memory_game.py
```

---

## How to Play

1. Enter your name when prompted
2. Select the number of cards: **8**, **10**, or **12**
3. Click any face-down card to flip it
4. Find its matching pair — matched cards disappear from the board
5. Complete all pairs in as few moves as possible to top the leaderboard

---

## Project Structure

```
memory-card-game/
├── memory_game.py              # Main game logic (Card + MemoryGame classes)
├── leaderboard.txt             # Persistent score storage
├── card_back.gif               # Card back image
├── quitbutton.gif              # Quit button graphic
├── winner.gif                  # Win screen overlay
├── quitmsg.gif                 # Quit confirmation overlay
├── card_warning.gif            # Invalid input error overlay
├── memory_game_2024/
│   └── front_images_cards/     # Card face images (playing cards + dogs)
└── Screenshots/
    ├── 01_name_input.png
    ├── 02_card_count.png
    └── 03_game_board.png
```

---

## Architecture

The game follows an **object-oriented design** with two core classes:

- **`Card`** — encapsulates position, images, flip state, match state, and click-detection logic
- **`MemoryGame`** — manages the board layout, event binding, leaderboard I/O, status updates, and win/quit flows

Event-driven interaction is handled via `turtle`'s `onclick` callbacks. A `click_lock` flag prevents duplicate selections while the mismatch animation plays.
