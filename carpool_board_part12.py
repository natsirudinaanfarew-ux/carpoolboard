# === Stage 12: Группировка ===
# Project: CarpoolBoard
from collections import defaultdict


def group_trips_by_date(trips):
    grouped = defaultdict(list)
    for trip in trips:
        grouped[trip['date']].append(trip)
    return grouped


def count_trips_by_date(trips):
    counts = defaultdict(int)
    for trip in trips:
        counts[trip['date']] += 1
    return dict(sorted(counts.items()))


if __name__ == '__main__':
    sample_trips = [
        {'route': 'Moscow-StPetersburg', 'date': '2024-03-15', 'seats': 3, 'price': 900},
        {'route': 'Moscow-Kazan', 'date': '2024-03-15', 'seats': 2, 'price': 700},
        {'route': 'Moscow-Nizhny', 'date': '2024-03-16', 'seats': 4, 'price': 650},
        {'route': 'Moscow-StPetersburg', 'date': '2024-03-16', 'seats': 1, 'price': 900},
    ]

    grouped = group_trips_by_date(sample_trips)
    for date, trips in grouped.items():
        print(f'{date}: {len(trips)} поездок')

    counts = count_trips_by_date(sample_trips)
    print('Статистика:', counts)
