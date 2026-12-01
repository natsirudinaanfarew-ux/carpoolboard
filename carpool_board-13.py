# === Stage 13: Постраничный вывод ===
# Project: CarpoolBoard
from typing import Dict, List, Tuple


class PaginationResult:
    def __init__(self, page: int, page_size: int,
                 total_items: int, total_pages: int,
                 items: List[object]):
        self.page = page
        self.page_size = page_size
        self.total_items = total_items
        self.total_pages = total_pages
        self.items = items

    def is_last_page(self) -> bool:
        return self.page == self.total_pages

    def has_previous_page(self) -> bool:
        return self.page > 1

    def has_next_page(self) -> bool:
        return self.page < self.total_pages

    def previous_page(self) -> "PaginationResult":
        return self._get_page(self.page - 1)

    def next_page(self) -> "PaginationResult":
        return self._get_page(self.page + 1)

    def _get_page(self, page: int) -> "PaginationResult":
        return PaginationResult(
            page=page,
            page_size=self.page_size,
            total_items=self.total_items,
            total_pages=self.total_pages,
            items=self.items,
        )


def normalize_page(page: int) -> int:
    return max(1, page)


def normalize_page_size(page_size: int) -> int:
    return max(1, page_size)


def paginate(items: List[object], page: int, page_size: int) -> PaginationResult:
    page = normalize_page(page)
    page_size = normalize_page_size(page_size)
    total_items = len(items)
    total_pages = (total_items + page_size - 1) // page_size
    if total_pages == 0:
        total_pages = 1
    if page > total_pages:
        page = total_pages
    start = (page - 1) * page_size
    end = start + page_size
    sliced = items[start:end]
    return PaginationResult(
        page=page,
        page_size=page_size,
        total_items=total_items,
        total_pages=total_pages,
        items=sliced,
    )


def build_page_range(result: PaginationResult) -> Tuple[int, int, int]:
    start = result.page * result.page_size - result.page_size + 1
    end = start + result.page_size - 1
    return start, end, result.total_pages


def format_summary(result: PaginationResult) -> str:
    start, end, total_pages = build_page_range(result)
    return (
        f"Страница {result.page} из {result.total_pages}, "
        f"поездок {start}-{end} из {result.total_items}"
    )


def get_page_size_hints() -> List[int]:
    return [10, 20, 50, 100]


def get_page_size_options(result: PaginationResult) -> List[Tuple[int, str]]:
    hints = get_page_size_hints()
    return [(size, f"{size} поездок") for size in hints]
