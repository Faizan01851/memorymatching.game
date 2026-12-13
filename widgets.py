# Chhote helper functions jo har screen par use hote hain.

import tkinter as tk

import settings


def clear_screen(root):
    for widget in root.winfo_children():
        widget.destroy()


def make_label(parent, text, font, color, bg=settings.BG):
    return tk.Label(parent, text=text, font=font, fg=color, bg=bg)


def make_button(parent, text, command, color=settings.PURPLE,
                hover=settings.PURPLE_HOVER, width=18):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        font=settings.BUTTON_FONT,
        bg=color,
        fg=settings.WHITE,
        activebackground=hover,
        activeforeground=settings.WHITE,
        width=width,
        pady=8,
        relief="flat",
        bd=0,
        cursor="hand2",
    )

    # Mouse upar aaye to color badle
    button.bind("<Enter>", lambda event: button.config(bg=hover))
    button.bind("<Leave>", lambda event: button.config(bg=color))

    return button
