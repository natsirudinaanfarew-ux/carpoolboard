# === Stage 21: Недельный отчёт ===
# Project: CarpoolBoard
from datetime import datetime


def parse_date(text):
    return datetime.strptime(text, "%Y-%m-%d").date()


def format_money(amount):
    return f"{amount:,.2f}"


def build_week_report(trips, passengers, start):
    header = [
        "ID", "Маршрут", "Дата", "Мест", "Цена",
        "Пассажиров", "Собрано", "Осталось",
    ]
    lines = [f"{'#':>4}  {'Маршрут':<20} {'Дата':<10} {'Мест':>4}  {'Цена':>8}  |  Пасс:  Собрано:  Остаток"]
    lines.append("-" * len(lines[0]))
    for trip in trips:
        date = parse_date(trip["date"])
        if date < start or date >= start + __import__("datetime").timedelta(days=7):
            continue
        collected = sum(
            1 for p in passengers
            if p["trip_id"] == trip["id"]
        )
        collected = min(collected, trip["seats"])
        total = trip["price"] * trip["seats"]
        collected_money = collected * trip["price"]
        lines.append(
            f"{trip['id']:>4}  {trip['route']:<20} {date.isoformat():<10} {trip['seats']:>4}  {format_money(trip['price']):>8}  |  {collected:>3}:  {format_money(collected_money):>8}  {format_money(total - collected_money)}"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    trips = [
        {"id": 1, "route": "Москва - Казань", "date": "2024-06-03", "seats": 4, "price": 1500},
        {"id": 2, "route": "Москва - Самара", "date": "2024-06-04", "seats": 3, "price": 1200},
        {"id": 3, "route": "Казань - Ульяновск", "date": "2024-06-05", "seats": 5, "price": 900},
    ]
    passengers = [
        {"trip_id": 1, "name": "Иван"},
        {"trip_id": 1, "name": "Мария"},
        {"trip_id": 2, "name": "Алексей"},
        {"trip_id": 2, "name": "Ольга"},
        {"trip_id": 2, "name": "Дмитрий"},
    ]
    start = datetime(2024, 6, 1).date()
    print(build_week_report(trips, passengers, start))
