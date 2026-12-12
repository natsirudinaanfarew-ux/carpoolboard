# === Stage 17: Статусы записей ===
# Project: CarpoolBoard
TRIP_STATUS = {
    "draft": "черновик",
    "published": "опубликована",
    "in_progress": "в пути",
    "completed": "завершена",
    "cancelled": "отменена",
}

TRIP_TRANSITIONS = {
    "draft": {"published", "cancelled"},
    "published": {"cancelled", "in_progress"},
    "in_progress": {"completed", "cancelled"},
    "completed": set(),
    "cancelled": set(),
}


class TripStatusError(Exception):
    """Исключение при недопустимом переходе статуса поездки."""


class TripStatus:
    def __init__(self, status):
        if status not in TRIP_STATUS:
            raise TripStatusError(
                f"Неизвестный статус: {status!r}. "
                f"Доступные: {', '.join(TRIP_STATUS)}"
            )
        self.status = status

    @property
    def label(self):
        return TRIP_STATUS[self.status]

    def can_transition_to(self, target):
        return target in TRIP_TRANSITIONS.get(self.status, set())

    def transition_to(self, target):
        if not self.can_transition_to(target):
            raise TripStatusError(
                f"Переход из {self.label!r} в {target!r} недопустим"
            )
        self.status = target
        return self

    def __repr__(self):
        return f"TripStatus({self.label!r})"

    def __eq__(self, other):
        return isinstance(other, TripStatus) and self.status == other.status
