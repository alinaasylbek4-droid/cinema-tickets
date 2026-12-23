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

    def is_valid(self, row, seat):
        return 1 <= row <= self.rows and 1 <= seat <= self.seats_per_row

    def is_free(self, row, seat):
        return self.is_valid(row, seat) and (row, seat) not in self.booked

    def seat_type(self, row):
        if row == self.rows:
            return "VIP"
        if row >= 3:
            return "комфорт"
        return "стандарт"

    def price(self, row):
        prices = {"стандарт": 1500, "комфорт": 2000, "VIP": 3500}
        return prices[self.seat_type(row)]

    def book(self, row, seat):
        if not self.is_valid(row, seat):
            return f"Қате орын: {row}-қатар, {seat}-орын"
        if not self.is_free(row, seat):
            return f"Орын бос емес: {row}-қатар, {seat}-орын"
        price = self.price(row)
        self.booked.add((row, seat))
        return f"Брондалды: {row}-қатар, {seat}-орын, {self.seat_type(row)}, {price} теңге"