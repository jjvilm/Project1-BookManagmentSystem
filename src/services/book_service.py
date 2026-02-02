from src.repositories.book_repository_protocol import BookRepositoryProtocol
from src.domain.book import Book

class BookService:
    def __init__(self, repo: BookRepositoryProtocol):
        self.repo = repo
    
    def get_all_books(self) -> list[Book]:
        return self.repo.get_all_books()
    
    def add_book(self, book: Book) -> str:
        return self.repo.add_book(book)
    
    def find_book_by_name(self, query: str) -> list[Book]:
        if not isinstance(query, str):
            raise TypeError('Please make sure you type a string, got something else')
        return self.repo.find_book_by_name(query)
    
    def del_book(self, book_id: str) -> bool:
        if not isinstance(book_id, str) or not book_id.strip():
            raise ValueError('Book ID must not be empty or whitespace')
        return self.repo.del_book(book_id)
    
    def update_book(self, book_id: str, book: Book) -> bool:
        if not isinstance(book_id, str) or not book_id.strip():
            raise ValueError('Book ID must not be empty or whitespace')
        if not isinstance(book, Book):
            raise TypeError('Expected a Book object, got something else')
        return self.repo.update_book(book_id, book)
