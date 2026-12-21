# === Stage 20: Общая сводка ===
# Project: CarpoolBoard
from collections import Counter


def summarize_trips(trips):
    count = len(trips)
    by_date = Counter(t.date for t in trips if t.date)
    by_date_sorted = dict(sorted(by_date.items(), key=lambda kv: kv[0]))
    recent = sorted(trips, key=lambda t: t.date, reverse=True)[:5]
    return count, by_date_sorted, recent


def summarize_trips(trips):
    count = len(trips)
    by_date = Counter(t.date for t in trips if t.date)
    by_date_sorted = dict(sorted(by_date.items(), key=lambda kv: kv[0]))
    recent = sorted(trips, key=lambda t: t.date, reverse=True)[:5]
    return count, by_date_sorted, recent
