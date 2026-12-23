import tkinter as tk
from tkinter import ttk

from cinema import Session
import database

SCHEDULE = {
    "Томирис": {"10:00": 1, "14:00": 2, "18:00": 2},
    "Бизнесмены": {"12:00": 1, "16:00": 3},
    "Аватар": {"11:00": 3, "19:00": 1, "21:30": 2},
}

BG = "#f8fafc"
TEXT = "#1e293b"
MUTED = "#64748b"
BUSY = "#94a3b8"
COLORS = {"стандарт": "#15803d", "комфорт": "#1d4ed8", "VIP": "#b45309"}

sessions = {(movie, time): Session(movie, time, hall)
            for movie, times in SCHEDULE.items()
            for time, hall in times.items()}

database.load(sessions)
window = tk.Tk()
window.title("Кинотеатр билеттері")
window.configure(bg=BG, padx=30, pady=20)
window.resizable(False, False)


def label(parent, text="", size=10, color=TEXT):
    return tk.Label(parent, text=text, bg=BG, fg=color, font=("Segoe UI", size))


top = tk.Frame(window, bg=BG)
top.pack()
label(top, "Фильм:").pack(side="left")
movie_box = ttk.Combobox(top, values=list(SCHEDULE), state="readonly", width=16)
movie_box.pack(side="left", padx=8)
label(top, "Уақыты:").pack(side="left")
time_box = ttk.Combobox(top, state="readonly", width=8)
time_box.pack(side="left", padx=8)

title = label(window, size=18)
title.pack(pady=(15, 5))
label(window, "━━━━━━━━━━  ЭКРАН  ━━━━━━━━━━", color=MUTED).pack(pady=5)

hall_frame = tk.Frame(window, bg=BG)
hall_frame.pack()
status = label(window, size=11)
buttons = {}


def current():
    return sessions[(movie_box.get(), time_box.get())]


def show_session(event=None):
    session = current()
    title.config(text=session.info())
    status.config(text="Орынды таңдаңыз", fg=TEXT)
    for (row, seat), button in buttons.items():
        if session.is_free(row, seat):
            button.config(text=seat, bg=COLORS[session.seat_type(row)])
        else:
            button.config(text="✕", bg=BUSY)


def change_movie(event=None):
    time_box.config(values=list(SCHEDULE[movie_box.get()]))
    time_box.current(0)
    show_session()


def choose(row, seat):
    result = current().book(row, seat)
    if result.startswith("Брондалды"):
        database.save(movie_box.get(), time_box.get(), row, seat)
    show_session()
    color = "#15803d" if result.startswith("Брондалды") else "#dc2626"
    status.config(text=result, fg=color)


first = next(iter(sessions.values()))
for row in range(1, first.rows + 1):
    label(hall_frame, f"{row}-қатар", color=MUTED).grid(row=row, column=0, padx=8)
    for seat in range(1, first.seats_per_row + 1):
        button = tk.Button(hall_frame, width=4, relief="flat", cursor="hand2",
                           font=("Segoe UI", 10, "bold"), fg="white",
                           command=lambda r=row, s=seat: choose(r, s))
        button.grid(row=row, column=seat, padx=3, pady=3)
        buttons[(row, seat)] = button

status.pack(pady=12)

legend = tk.Frame(window, bg=BG)
legend.pack()
for row in (1, 3, first.rows):
    name = first.seat_type(row)
    label(legend, f"■ {name}: {first.price(row)} тг",
          color=COLORS[name]).pack(side="left", padx=8)
label(legend, "✕ бос емес", color=MUTED).pack(side="left", padx=8)

movie_box.bind("<<ComboboxSelected>>", change_movie)
time_box.bind("<<ComboboxSelected>>", show_session)
movie_box.current(0)
change_movie()

window.mainloop()