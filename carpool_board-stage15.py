# === Stage 15: Поиск дубликатов ===
# Project: CarpoolBoard
import hashlib
from typing import Iterable, List, Tuple


def _normalize_route(route: str) -> str:
    return (
        " ".join(route.split())
        .strip()
        .lower()
        .replace("м.", "")
        .replace("г.", "")
        .replace("ул.", "")
        .replace("пр.", "")
        .replace("ш.", "")
    )


def _normalize_date(date: str) -> str:
    return date.strip().lower().replace(".", "").replace("-", "").replace("/", "")


def _normalize_seats(seats: int) -> str:
    return str(int(seats)).zfill(6)


def _normalize_price(price: float) -> str:
    return f"{float(price):.2f}"


def _normalize_trip(trip: dict) -> str:
    return "|".join(
        [
            _normalize_route(trip.get("route", "")),
            _normalize_date(trip.get("date", "")),
            _normalize_seats(trip.get("seats", 0)),
            _normalize_price(trip.get("price", 0)),
        ]
    )


def find_duplicate_trips(trips: Iterable[dict]) -> List[Tuple[dict, dict]]:
    normalized_map: dict[str, List[dict]] = {}
    for trip in trips:
        key = _normalize_trip(trip)
        normalized_map.setdefault(key, []).append(trip)
    duplicates: List[Tuple[dict, dict]] = []
    for candidates in normalized_map.values():
        if len(candidates) > 1:
            for i in range(len(candidates)):
                for j in range(i + 1, len(candidates)):
                    duplicates.append((candidates[i], candidates[j]))
    return duplicates


def find_duplicate_trips_by_hash(trips: Iterable[dict]) -> List[dict]:
    hashes: dict[str, dict] = {}
    for trip in trips:
        key = _normalize_trip(trip)
        digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
        hashes[digest] = trip
    return list(hashes.values())


def group_duplicate_trips(trips: Iterable[dict]) -> dict[str, List[dict]]:
    normalized_map: dict[str, List[dict]] = {}
    for trip in trips:
        key = _normalize_trip(trip)
        normalized_map.setdefault(key, []).append(trip)
    return {key: group for key, group in normalized_map.items() if len(group) > 1}
