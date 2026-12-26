# === Stage 22: Месячный отчёт ===
# Project: CarpoolBoard
from collections import defaultdict


def build_month_report(trips, current_month):
    """Собрать сводку за текущий месяц и сравнить с предыдущим.

    trips - список объектов поездок с полями month, date,
             passengers_count, revenue.
    current_month - строка 'YYYY-MM', за который формируется отчёт.
    """
    current_window = _window(current_month)
    previous_window = _window(current_month, shift=-1)

    current_total_revenue = 0
    previous_total_revenue = 0
    current_trips_count = 0
    previous_trips_count = 0
    current_passengers = defaultdict(int)
    previous_passengers = defaultdict(int)
    current_by_route = defaultdict(int)
    previous_by_route = defaultdict(int)

    for trip in trips:
        month = getattr(trip, "month", str(trip.get("month", "")))
        if month == current_window:
            current_total_revenue += _amount(trip)
            current_trips_count += 1
            current_passengers[_passengers(trip)] += 1
            current_by_route[_route(trip)] += 1
        elif month == previous_window:
            previous_total_revenue += _amount(trip)
            previous_trips_count += 1
            previous_passengers[_passengers(trip)] += 1
            previous_by_route[_route(trip)] += 1

    revenue_delta = current_total_revenue - previous_total_revenue
    revenue_delta_pct = (
        (revenue_delta / previous_total_revenue * 100)
        if previous_total_revenue else 0.0
    )
    trips_delta = current_trips_count - previous_trips_count

    return {
        "current_month": current_window,
        "previous_month": previous_window,
        "current_revenue": current_total_revenue,
        "previous_revenue": previous_total_revenue,
        "revenue_delta": revenue_delta,
        "revenue_delta_pct": round(revenue_delta_pct, 2),
        "current_trips": current_trips_count,
        "previous_trips": previous_trips_count,
        "trips_delta": trips_delta,
        "current_passengers": dict(current_passengers),
        "previous_passengers": dict(previous_passengers),
        "current_by_route": dict(current_by_route),
        "previous_by_route": dict(previous_by_route),
    }


def _window(month, shift=0):
    year, _, m = month.partition("-")
    m = int(m)
    m = (m - 1 + shift) % 12 + 1
    year = int(year) + (shift < 0 and m < 12)
    return f"{year:04d}-{m:02d}"


def _amount(trip):
    return float(getattr(trip, "revenue", 0) or trip.get("revenue", 0) or 0)


def _passengers(trip):
    value = getattr(trip, "passengers_count", None) or trip.get("passengers_count", 0)
    return int(value)


def _route(trip):
    return getattr(trip, "route", None) or trip.get("route", "unknown")
