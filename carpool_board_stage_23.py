# === Stage 23: Серии по дням ===
# Project: CarpoolBoard
from datetime import date, timedelta


def find_consecutive_streaks(events, field="day", minimum=2):
    """Находит серии подряд идущих дней из списка событий.

    Событие должно содержать поле, указанное в параметре field,
    являющееся объектом datetime или date.

    Серией считается максимальная последовательность событий,
    дни которых идут подряд без пропусков. Длина серии меньше
    minimum отбрасывается.

    Возвращает список кортежей (day, count), отсортированный по дате.
    """
    if minimum < 2:
        raise ValueError("minimum должен быть не меньше 2")

    days = []
    for event in events:
        value = getattr(event, field)
        if isinstance(value, str):
            value = _parse_date(value)
        if not isinstance(value, (date, timedelta)):
            raise TypeError("поле %s должно быть date или datetime" % field)
        days.append(value)

    streaks = []
    if not days:
        return streaks

    current = [days[0]]
    for value in days[1:]:
        if isinstance(value, timedelta):
            expected = current[0] + timedelta(days=len(current))
            if value != expected:
                streaks.append(_finalize(current, minimum))
                current = [value]
            else:
                current.append(value)
        else:
            expected = current[0] + timedelta(days=len(current))
            if value == expected:
                current.append(value)
            else:
                streaks.append(_finalize(current, minimum))
                current = [value]
    streaks.append(_finalize(current, minimum))
    return streaks


def _parse_date(text):
    return date.fromisoformat(text)


def _finalize(days, minimum):
    if len(days) < minimum:
        return None
    start = days[0]
    end = days[-1]
    return (start, len(days))
