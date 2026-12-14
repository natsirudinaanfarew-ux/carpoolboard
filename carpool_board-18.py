# === Stage 18: Смена статуса ===
# Project: CarpoolBoard
ALLOWED_TRANSITIONS = {
    "new": {"accepted": "confirmed", "cancelled": "cancelled"},
    "confirmed": {"cancelled": "cancelled", "in_progress": "in_progress"},
    "in_progress": {"cancelled": "cancelled", "completed": "completed"},
    "cancelled": set(),
    "completed": set(),
}

VALID_STATUSES = set(ALLOWED_TRANSITIONS.keys())


class InvalidTransitionError(Exception):
    pass


class Ride:
    def __init__(self, route, date, seats, price):
        self.route = route
        self.date = date
        self.seats = seats
        self.price = price
        self.status = "new"
        self.reason = None

    @classmethod
    def from_dict(cls, data):
        return cls(
            route=data["route"],
            date=data["date"],
            seats=data["seats"],
            price=data["price"],
        )

    def change_status(self, new_status, reason=None):
        if new_status not in VALID_STATUSES:
            raise InvalidTransitionError(f"Недопустимый статус: {new_status}")
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise InvalidTransitionError(
                f"Переход из '{self.status}' в '{new_status}' запрещён"
            )
        self.status = new_status
        self.reason = reason
        return self

    def to_dict(self):
        return {
            "route": self.route,
            "date": self.date,
            "seats": self.seats,
            "price": self.price,
            "status": self.status,
            "reason": self.reason,
        }
