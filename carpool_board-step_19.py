# === Stage 19: Просмотр истории ===
# Project: CarpoolBoard
def format_trip_history(trip):
    """Формирует компактную строку истории записи «поездка».

    Принимает словарь trip со следующими полями:
      маршрут (str)
      дата (str)
      мест (int)
      цена (float или int)

    Возвращает строку в формате:
      «Поездка: {маршрут} | Дата: {дата} | Мест: {мест} | Цена: {цена} руб.»
    """
    route = trip.get("маршрут", "")
    date = trip.get("дата", "")
    seats = trip.get("мест", 0)
    price = trip.get("цена", 0)

    if price is None:
        price_display = "бесплатно"
    else:
        price_display = f"{price} руб."

    history_line = (
        f"Поездка: {route} | "
        f"Дата: {date} | "
        f"Мест: {seats} | "
        f"Цена: {price_display}"
    )
    return history_line


def format_trip_history_list(trips):
    """Формирует список строк истории для нескольких записей «поездка».

    Принимает список словарей trips, каждый из которых описывает одну
    поездку. Возвращает список строк, сформированных с помощью
    format_trip_history.
    """
    history_lines = []
    for trip in trips:
        history_lines.append(format_trip_history(trip))
    return history_lines


if __name__ == "__main__":
    sample_trip = {
        "маршрут": "Москва -> Санкт-Петербург",
        "дата": "2024-05-15",
        "мест": 3,
        "цена": 1500,
    }

    history = format_trip_history(sample_trip)
    print(history)

    sample_trips = [
        {
            "маршрут": "Казань -> Уфа",
            "дата": "2024-06-01",
            "мест": 2,
            "цена": 900,
        },
        {
            "маршрут": "Екатеринбург -> Пермь",
            "дата": "2024-07-20",
            "мест": 4,
            "цена": 750.5,
        },
    ]

    trip_histories = format_trip_history_list(sample_trips)
    for line in trip_histories:
        print(line)
