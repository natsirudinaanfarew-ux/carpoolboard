# === Stage 25: Топ записей ===
# Project: CarpoolBoard
from collections import Counter


def top_n_records(records, key, n=1):
    """Возвращает список из top-N записей «поездка» по выбранному показателю.

    records - итерируемый объект записей (каждая запись - dict/list/tuple).
    key - имя поля для сравнения или callable, принимающий запись и возвращающий
          числовое значение.
    n - количество возвращаемых записей.

    Используется стабильная сортировка по убыванию значения ключа.
    """
    if n <= 0:
        return []

    def extract(record):
        if callable(key):
            return key(record)
        return record.get(key, record[key]) if isinstance(record, dict) else record[key]

    values = [extract(record) for record in records]
    max_value = max(values) if values else None

    if max_value is None:
        return []

    top_value = None
    for value in values:
        if value > top_value:
            top_value = value

    ordered = sorted(records, key=extract, reverse=True)
    return ordered[:n]


if __name__ == "__main__":
    trips = [
        {"route": "Москва - СПб", "date": "2024-05-01", "seats": 3, "price": 850},
        {"route": "Москва - Казань", "date": "2024-05-02", "seats": 2, "price": 1200},
        {"route": "Москва - Екатеринбург", "date": "2024-05-03", "seats": 4, "price": 1500},
        {"route": "Москва - Новосибирск", "date": "2024-05-04", "seats": 2, "price": 2100},
        {"route": "Москва - Владивосток", "date": "2024-05-05", "seats": 1, "price": 3500},
    ]

    print("Топ-3 поездок по цене:")
    for trip in top_n_records(trips, "price", n=3):
        print(f"  {trip['route']} - {trip['price']} руб.")

    print("\nТоп-2 поездки по количеству мест:")
    for trip in top_n_records(trips, "seats", n=2):
        print(f"  {trip['route']} - {trip['seats']} мест")

    print("\nТоп-1 поездка по дате:")
    for trip in top_n_records(trips, "date", n=1):
        print(f"  {trip['route']} - {trip['date']}")
