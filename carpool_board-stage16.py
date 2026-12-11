from __future__ import annotations


def _pick(field: str, a: object, b: object, *, default: object = None) -> object:
    if a is not None and b is not None:
        return a if a != b else b
    if a is not None:
        return a
    if b is not None:
        return b
    return default


def merge_trips(first: dict, second: dict, *, winner: dict | None = None) -> dict:
    """Объединить две записи «поездка», выбрав победителя для каждого поля.

    Поля: маршрут, дата, мест, цена.
    Победитель в поле — это значение из winner, если там оно задано,
    иначе берётся из первой записи, затем из второй, иначе дефолт.
    """
    fields = ("маршрут", "дата", "мест", "цена")

    route = _pick("маршрут", first.get("маршрут"), second.get("маршрут"), default="Не указан")
    date = _pick("дата", first.get("дата"), second.get("дата"), default=None)
    seats = _pick("мест", first.get("мест"), second.get("мест"), default=1)
    price = _pick("цена", first.get("цена"), second.get("цена"), default=0)

    merged: dict[str, object] = {}
    if winner is not None:
        for key in fields:
            if winner.get(key) is not None:
                merged[key] = winner[key]
        if not merged:
            merged["маршрут"] = route
            merged["дата"] = date
            merged["мест"] = seats
            merged["цена"] = price
    else:
        merged["маршрут"] = route
        merged["дата"] = date
        merged["мест"] = seats
        merged["цена"] = price

    return merged


def merge_trips_objects(first: dict, second: dict, winner: dict | None = None) -> dict:
    return merge_trips(first, second, winner=winner)


def main() -> None:
    """Точка входа проекта CarpoolBoard."""
    print("CarpoolBoard: демонстрационный запуск")


if __name__ == "__main__":
    a = {"маршрут": "Москва-Петербург", "дата": "2024-05-01", "мест": 3, "цена": 1500}
    b = {"маршрут": "Москва-Петербург", "дата": "2024-05-02", "мест": 2, "цена": 1400}
    print(merge_trips_objects(a, b, winner={"маршрут": "СПб-Москва"}))
