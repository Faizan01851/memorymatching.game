# Game yahan se run karo:  python main.py

import tkinter as tk

import game
import settings


def main():
    root = tk.Tk()
    root.title(settings.WINDOW_TITLE)
    root.geometry(f"{settings.WINDOW_WIDTH}x{settings.WINDOW_HEIGHT}")
    root.configure(bg=settings.BG)
    root.state("zoomed")

    game.root = root
    game.show_menu()

    root.mainloop()


if __name__ == "__main__":
    main()
