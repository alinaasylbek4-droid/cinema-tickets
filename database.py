import sqlite3

db = sqlite3.connect("cinema.db")
db.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        movie TEXT,
        time TEXT,
        row INTEGER,
        seat INTEGER,
        UNIQUE (movie, time, row, seat)
    )
""")


def load(sessions):
    for movie, time, row, seat in db.execute("SELECT * FROM bookings"):
        if (movie, time) in sessions:
            sessions[(movie, time)].booked.add((row, seat))


def save(movie, time, row, seat):
    with db:
        db.execute("INSERT INTO bookings VALUES (?, ?, ?, ?)",
                   (movie, time, row, seat))