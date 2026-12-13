# Menu aur result (win / game over) wali screens.

import os
import tkinter as tk

import settings
from widgets import clear_screen, make_label, make_button


def show_menu(root, start_level):
    clear_screen(root)

    make_label(root, "MEMORY MASTERS", settings.TITLE_FONT,
               settings.WHITE).pack(pady=(110, 10))

    make_label(root, "ANIMAL & FLOWER MATCHING GAME", settings.FONT,
               settings.PURPLE).pack(pady=5)

    make_label(root, "Remember the pictures and find matching pairs!",
               settings.SMALL_FONT, settings.GRAY).pack(pady=20)

    make_label(root, "SELECT LEVEL", settings.BUTTON_FONT,
               settings.GREEN).pack(pady=(30, 10))

    for name in settings.LEVELS:
        make_button(
            root,
            name.upper(),
            lambda name=name: start_level(name),
        ).pack(pady=7)


IMAGE_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "images")


def show_icon(root, name):
    picture = tk.PhotoImage(file=os.path.join(IMAGE_FOLDER, name + ".png"))
    label = tk.Label(root, image=picture, bg=settings.BG)
    label.image = picture    # reference rakhna zaroori hai
    label.pack(pady=(60, 10))


def show_result(root, title, title_color, message, details, buttons):
    # buttons = list of (text, command)
    clear_screen(root)

    # Green = jeet (khush icon), warna haar (udaas icon)
    if title_color == settings.GREEN:
        show_icon(root, "happy")
    else:
        show_icon(root, "sad")

    make_label(root, title, settings.TITLE_FONT,
               title_color).pack(pady=10)

    make_label(root, message, settings.FONT,
               settings.WHITE).pack(pady=10)

    make_label(root, details, settings.FONT,
               settings.GRAY).pack(pady=25)

    for text, command in buttons:
        make_button(root, text, command).pack(pady=8)
