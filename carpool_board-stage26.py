# === Stage 26: Текстовая гистограмма ===
# Project: CarpoolBoard
from collections import Counter


def build_bar(value):
    if value is None:
        return ""
    try:
        count = max(0, int(value))
    except (TypeError, ValueError):
        return ""
    return "█" * count


def histogram(data, label=None):
    counts = Counter()
    for item in data:
        try:
            counts[int(item)] += 1
        except (TypeError, ValueError):
            continue
    lines = []
    if label:
        lines.append(label)
    for seat, count in sorted(counts.items()):
        lines.append(f"{seat:>4} | {build_bar(count)} {count}")
    return "\n".join(lines)


def render(data, label="Распределение мест:"):
    table = histogram(data, label)
    total = sum(counts(data))
    divider = "=" * (len(label) + 20)
    return f"{label}\n{divider}\n{table}\nВсего пассажиров: {total}"


def counts(data):
    result = Counter()
    for item in data:
        try:
            result[int(item)] += 1
        except (TypeError, ValueError):
            continue
    return result


if __name__ == "__main__":
    trips = [1, 2, 2, 3, 4, 4, 4, 5, 5, 6, 6, 6, 6, 7, 8, 8, 9, 10, 12, 15]
    print(render(trips))
