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

    def update_book(self):
        try:
            book_id = input("Enter Book ID you'd like to update: ").strip()
            if not book_id:
                print('No book ID provided')
                return
        
            # Get the existing book first
            books = self.book_svc.get_all_books()
            existing_book = next((b for b in books if b.book_id == book_id), None)
            
            if not existing_book:
                print(f'No book found with ID: {book_id}')
                return
            
            # Display current book info
            print(f'\nCurrent book details:')
            print(f'Title: {existing_book.title}')
            print(f'Author: {existing_book.author}')
            print(f'Genre: {existing_book.genre}')
            print(f'Publication Year: {existing_book.publication_year}')
            print(f'Page Count: {existing_book.page_count}')
            print(f'Price (USD): {existing_book.price_usd}')
            print(f'Publisher: {existing_book.publisher}')
            print(f'Average Rating: {existing_book.average_rating}')
            
            # Ask which field to update
            print('\nWhich field would you like to update?')
            print('Options: title, author, genre, publication_year, page_count, ' \
                'price_usd, publisher, average_rating, ratings_count, language, ' \
                'format, in_print, sales_millions')
            
            field = input('Enter field name: ').strip().lower()
            
            if field not in ['title', 'author', 'genre', 'publication_year', 
                            'page_count', 'price_usd', 'publisher', 'average_rating',
                            'ratings_count', 'language', 'format', 'in_print', 
                            'sales_millions']:
                print('Invalid field name')
                return
            
            new_value = input(f'Enter new value for {field}: ').strip()
            
            # Type conversion based on field
            if field in ['publication_year', 'page_count', 'ratings_count']:
                new_value = int(new_value) if new_value else None
            elif field in ['price_usd', 'average_rating', 'sales_millions']:
                new_value = float(new_value) if new_value else None
            elif field == 'in_print':
                new_value = new_value.lower() in ['true', 'yes', '1']
            
            # Update the field
            setattr(existing_book, field, new_value)
            
            # Save the updated book
            result = self.book_svc.update_book(book_id, existing_book)
            
            if result:
                print(f'Book {field} updated successfully!')
            else:
                print('Failed to update book')
            
        except ValueError as e:
            print(f'Invalid input: {e}')
        except Exception as e:
            print(f'Something went wrong!: {e}')
    