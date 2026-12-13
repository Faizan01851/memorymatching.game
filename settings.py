# Game ki saari settings yahan hain.
# Colors, fonts, cards ya time badalna ho to sirf yeh file edit karo.

# Window
WINDOW_TITLE = "Memory Masters"
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 720

# Colors
BG = "#12142A"
PANEL = "#1D1F3D"
PURPLE = "#7955D9"
PURPLE_HOVER = "#9373EC"
WHITE = "#FFFFFF"
BLACK = "#000000"
GREEN = "#3CD296"
RED = "#FF5555"
GRAY = "#B0B0C8"

# Fonts
TITLE_FONT = ("Arial", 30, "bold")
FONT = ("Arial", 16, "bold")
BUTTON_FONT = ("Arial", 13, "bold")
SMALL_FONT = ("Arial", 12)
EMOJI_FONT = ("Segoe UI Emoji", 30)

# Levels: har level ke pictures, time (seconds) aur max moves
LEVELS = {
    "Easy": {
        "pictures": ["🐱", "🐶", "🌸", "🌻", "🦋", "🐰"],
        "time": 30,
        "moves": 12,
        "columns": 4,
    },
    "Medium": {
        "pictures": ["🐱", "🐶", "🌸", "🌻", "🦋", "🐰", "🌹", "🐼"],
        "time": 60,
        "moves": 16,
        "columns": 4,
    },
    "Hard": {
        "pictures": ["🐱", "🐶", "🌸", "🌻", "🦋", "🐰", "🌹", "🐼",
                     "🐸", "🦊"],
        "time": 90,
        "moves": 22,
        "columns": 5,
    },
}

# Game rules
MATCH_POINTS = 10
CARD_SIZE = 95           # pixels

# Timing (milliseconds)
SHUFFLE_START = 2000     # preview mein shuffle kab shuru ho
SHUFFLE_END = 4000       # shuffle kab band ho
SHUFFLE_SPEED = 350
PREVIEW_TIME = 5000      # cards kab chhup jayein
HIDE_DELAY = 800         # ghalat jora kitni der dikhe
