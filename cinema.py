from dataclasses import dataclass, field


@dataclass
class Session:
    movie: str
    time: str
    hall: int
    rows: int = 5
    seats_per_row: int = 8
    booked: set = field(default_factory=set)

    def info(self):
        return f"{self.movie}, {self.time}, {self.hall}-зал"