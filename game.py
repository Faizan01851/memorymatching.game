# Game ki main logic: cards, preview, timer aur matching.

import os
import random
import time
import tkinter as tk

import screens
import settings
from widgets import clear_screen, make_label, make_button

# Game variables
root = None
level = "Easy"
game_state = "menu"      # menu, preview, playing, finished

cards = []
flipped = []
matched = []
card_buttons = []

score = 0
moves = 0
end_time = 0

jobs = []                # pending root.after() kaam

# Har emoji ki rangeen picture "images" folder mein hai
IMAGE_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "images")
IMAGE_NAMES = {
    "🐱": "cat", "🐶": "dog", "🌸": "blossom", "🌻": "sunflower",
    "🦋": "butterfly", "🐰": "rabbit", "🌹": "rose", "🐼": "panda",
    "🐸": "frog", "🦊": "fox",
}
images = {}              # load ki hui pictures

score_label = None
moves_label = None
time_label = None
message_label = None


def later(delay, function):
    jobs.append(root.after(delay, function))


def cancel_jobs():
    # Purane timers band karo taake nayi game mein gadbad na ho
    for job in jobs:
        root.after_cancel(job)
    jobs.clear()


def show_menu():
    global game_state

    cancel_jobs()
    game_state = "menu"
    screens.show_menu(root, start_level)


def start_level(new_level):
    global level, game_state, cards, flipped, matched, score, moves

    cancel_jobs()

    level = new_level
    cards = settings.LEVELS[level]["pictures"] * 2
    random.shuffle(cards)

    flipped = []
    matched = []
    score = 0
    moves = 0
    game_state = "preview"

    build_board()
    show_all_cards()

    preview_start = time.time()
    later(settings.SHUFFLE_START, lambda: shuffle_preview(preview_start))
    later(settings.PREVIEW_TIME, finish_preview)


def make_stat(parent, text, color):
    label = make_label(parent, text, settings.FONT, color, settings.PANEL)
    label.pack(side="left", padx=30, pady=8)
    return label


def build_board():
    global score_label, moves_label, time_label, message_label, card_buttons

    clear_screen(root)

    make_label(root, "MEMORY MASTERS", settings.TITLE_FONT,
               settings.WHITE).pack(pady=(10, 0))

    make_label(root, "LEVEL: " + level.upper(), settings.BUTTON_FONT,
               settings.PURPLE).pack()

    # Score, moves aur time
    info = tk.Frame(root, bg=settings.PANEL)
    info.pack(pady=8)

    score_label = make_stat(info, "SCORE: 0", settings.GREEN)
    moves_label = make_stat(info, f"MOVES: 0/{settings.LEVELS[level]['moves']}",
                            settings.WHITE)
    time_label = make_stat(info, f"TIME: {settings.LEVELS[level]['time']}",
                           settings.WHITE)

    message_label = make_label(root, "REMEMBER THE CARDS!",
                               settings.FONT, settings.GREEN)
    message_label.pack()

    # Cards
    board = tk.Frame(root, bg=settings.BG)
    board.pack(pady=5)

    card_buttons = []

    columns = settings.LEVELS[level]["columns"]

    for i in range(len(cards)):
        # Frame se card ka size har computer par same rehta hai
        holder = tk.Frame(board, width=settings.CARD_SIZE,
                          height=settings.CARD_SIZE, bg=settings.BG)
        holder.grid(row=i // columns, column=i % columns,
                    padx=6, pady=6)
        holder.pack_propagate(False)

        button = tk.Button(
            holder,
            font=settings.EMOJI_FONT,
            relief="flat",
            bd=0,
            cursor="hand2",
            command=lambda i=i: select_card(i),
        )
        button.pack(fill="both", expand=True)
        card_buttons.append(button)

    # Neeche ke buttons
    controls = tk.Frame(root, bg=settings.BG)
    controls.pack(pady=8)

    make_button(controls, "RESTART", lambda: start_level(level),
                width=12).pack(side="left", padx=10)
    make_button(controls, "MENU", show_menu,
                width=12).pack(side="left", padx=10)


def get_image(picture):
    if picture not in images:
        path = os.path.join(IMAGE_FOLDER, IMAGE_NAMES[picture] + ".png")
        images[picture] = tk.PhotoImage(file=path)
    return images[picture]


def set_card(index, face_up):
    button = card_buttons[index]

    if not face_up:
        text, image, color = "?", "", settings.PURPLE
    elif index in matched:
        text, image, color = "", get_image(cards[index]), settings.GREEN
    else:
        text, image, color = "", get_image(cards[index]), settings.WHITE

    button.config(text=text, image=image, bg=color, fg=settings.WHITE,
                  activebackground=color, activeforeground=settings.WHITE)


def show_all_cards():
    for i in range(len(cards)):
        set_card(i, True)


def update_cards():
    for i in range(len(cards)):
        set_card(i, i in flipped or i in matched)


def shuffle_preview(preview_start):
    elapsed = (time.time() - preview_start) * 1000

    if game_state == "preview" and elapsed < settings.SHUFFLE_END:
        message_label.config(text="SHUFFLING...")
        random.shuffle(cards)
        show_all_cards()
        later(settings.SHUFFLE_SPEED,
              lambda: shuffle_preview(preview_start))
    elif game_state == "preview":
        message_label.config(text="REMEMBER THE CARDS!")


def finish_preview():
    global game_state, end_time

    game_state = "playing"
    end_time = time.time() + settings.LEVELS[level]["time"]
    message_label.config(text="FIND THE MATCHING PAIRS!")

    update_cards()
    update_timer()


def update_timer():
    if game_state != "playing":
        return

    remaining = round(end_time - time.time())

    if remaining <= 0:
        show_game_over("Time is Over!")
        return

    color = settings.RED if remaining <= 10 else settings.WHITE
    time_label.config(text=f"TIME: {remaining}", fg=color)
    later(1000, update_timer)


def select_card(index):
    global moves, score, game_state

    if game_state != "playing":
        return

    if index in flipped or index in matched or len(flipped) == 2:
        return

    flipped.append(index)
    update_cards()

    if len(flipped) < 2:
        return

    moves += 1
    max_moves = settings.LEVELS[level]["moves"]
    moves_label.config(text=f"MOVES: {moves}/{max_moves}")

    first, second = flipped
    is_match = cards[first] == cards[second]

    if is_match:
        matched.extend(flipped)
        flipped.clear()
        score += settings.MATCH_POINTS
        score_label.config(text=f"SCORE: {score}")
        update_cards()

    if len(matched) == len(cards):
        game_state = "finished"
        later(700, show_win)
    elif moves >= max_moves:
        game_state = "finished"
        later(700, lambda: show_game_over("Moves are Over!"))
    elif not is_match:
        later(settings.HIDE_DELAY, hide_wrong_cards)


def hide_wrong_cards():
    if game_state == "playing":
        flipped.clear()
        update_cards()


def show_win():
    cancel_jobs()

    names = list(settings.LEVELS)
    position = names.index(level)

    if position + 1 < len(names):
        next_level = names[position + 1]
        button_text = "NEXT: " + next_level.upper()
    else:
        next_level = names[0]
        button_text = "PLAY AGAIN"

    screens.show_result(
        root,
        "LEVEL COMPLETED!",
        settings.GREEN,
        "Congratulations!",
        f"Score: {score}     Moves: {moves}",
        [(button_text, lambda: start_level(next_level)),
         ("MENU", show_menu)],
    )


def show_game_over(reason):
    global game_state

    cancel_jobs()
    game_state = "finished"

    screens.show_result(
        root,
        "GAME OVER!",
        settings.RED,
        reason,
        f"Score: {score}     Moves: {moves}",
        [("TRY AGAIN", lambda: start_level(level)),
         ("MENU", show_menu)],
    )
