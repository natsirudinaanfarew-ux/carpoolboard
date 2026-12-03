# === Stage 14: Быстрые фильтры ===
# Project: CarpoolBoard
from datetime import date, timedelta


def today_trips(trips):
    return [t for t in trips if t["date"] == date.today()]


def this_week_trips(trips):
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    sunday = monday + timedelta(days=6)
    return [t for t in trips if monday <= t["date"] <= sunday]


def overdue_trips(trips):
    return [t for t in trips if t["date"] < date.today()]


def filter_trips(trips, mode):
    if mode == "today":
        return today_trips(trips)
    if mode == "this_week":
        return this_week_trips(trips)
    if mode == "overdue":
        return overdue_trips(trips)
    return []
