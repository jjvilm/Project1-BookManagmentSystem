import json
from src.domain.book import Book  # this will be reading and writing json
from src.repositories.book_repository_protocol import BookRepositoryProtocol

class BookRepository(BookRepositoryProtocol):
    def __init__(self, filepath: str="books.json"):
        self.filepath = filepath
    
    def get_all_books(self) -> list[Book]:
        with open(self.filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return [Book.from_dict(item) for item in data] 

    def add_book(self, book: Book) -> str:
        books = self.get_all_books()
        books.append(book)
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump([b.to_dict() for b in books], f, indent=2)
        return book.book_id
    
    def find_book_by_name(self, query):
        books = self.get_all_books()
        return [book for book in books if book.title.lower() == query.lower()]

    def del_book(self, book_id: str) -> None:
        books = self.get_all_books()
        book_count = len(books)
        # creates new list of books, w/o the book_id passed in
        books = [book for book in books if book.book_id != book_id]
        
        if len(books) == book_count:
            return False
        
        # overwrites the file with the new list of books
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump([b.to_dict() for b in books], f, indent=2)
        return True

    def update_book(self, book_id: str, book: Book) -> bool:
        books = self.get_all_books()
        found = False
    
        for i, existing_book in enumerate(books):
            if existing_book.book_id == book_id:
                book.book_id = book_id
                books[i] = book
                found = True
                break
        
        if not found:
            return False
    
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump([b.to_dict() for b in books], f, indent=2)
        return True
    