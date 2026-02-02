from typing import Protocol
from src.domain.book import Book

class BookRepositoryProtocol(Protocol):
    def get_all_books(self) -> list[Book]:
        ... # ellipsis means "to be implemented"

    def add_book(self, book: Book) -> str:
        ...
    def del_book(self, book_id: str) -> None:
        ...
    def find_book_by_name(self, query: str) -> list[Book]:
        ...
    def update_book(self, book_id: str, book: Book) -> bool:
        ...
    