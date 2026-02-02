from src.services import generate_books
from src.domain.book import Book
from src.services.book_service import BookService
from src.repositories.book_repository import BookRepository
from src.services.book_analytics_service import BookAnalyticsService
import requests


class BookREPL():
    def __init__(self, book_svc: BookService, book_analytics_svc: BookAnalyticsService):
        # Used to break out of the REPL loop
        self.running = True
        self.book_svc = book_svc
        self.book_analytics_svc = book_analytics_svc
    
    def start(self):
        print("Welcom to the book app! Type \'Help\' for a list of commands!")
        while self.running:
            cmd = input(">>>").strip()
            self.handle_command(cmd)

    def handle_command(self, cmd):
        if cmd == 'exit':
            self.running = False
            print("Goodbye!")
        elif cmd == 'getAllRecords':
            self.get_all_records()
        elif cmd == 'addBook':
            self.add_book()
        elif cmd == 'delBook':
            self.del_book()
        elif cmd == 'updateBook':
            self.update_book()
        elif cmd == 'findByName':
            self.find_book_by_name()
        elif cmd == 'getJoke':
            self.get_joke()
        elif cmd == 'getAveragePrice':
            self.get_average_price()
        elif cmd == 'getTopBooks':
            self.get_top_books()
        elif cmd == 'getValuesScores':
            self.get_value_scores()
        elif cmd == 'help':
            print("Available commands: " \
            "findByName, " \
            "addBook, " \
            "delBook", \
            "updateBook", \
            "getAllRecords," \
            "getJoke, " \
            "help, " \
            "exit")
        else:
            print("Unknown command. Try again!")

    def get_joke(self):
        try:
            url = "https://api.chucknorris.io/jokes/random"
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            print(response.json()['value'])
        except requests.exceptions.Timeout:
            print("Request timed out.")
        except requests.exceptions.HTTPError as e:
            print(f"HTTP Error: {e}")
        except requests.exceptions.RequestException as e:
            print(f"Something else went wrong: {e}")

    def find_book_by_name(self):
        query = input("Please enter bookname: ").strip()
        books = self.book_svc.find_book_by_name(query)
        if books:
            print(books)
        else:
            print("No book found with that name.")

    def get_average_price(self):
        books = self.book_svc.get_all_books()
        avg_price = self.book_analytics_svc.average_price(books)
        print(avg_price)

    def get_top_books(self):
        books = self.book_svc.get_all_books()
        top_rated_books = self.book_analytics_svc.top_rated(books)
        print(top_rated_books)

    def get_value_scores(self):
        books = self.book_svc.get_all_books()
        value_scores = self.book_analytics_svc.value_scores(books)
        print(value_scores)

    def get_all_records(self):
        books = self.book_svc.get_all_books()
        print(books)

    def add_book(self):
        try:
            print('Enter book details:')
            title = input('title: ')
            author = input('author: ')
            book = Book(title=title, author=author)
            new_book_id = self.book_svc.add_book(book)
            print(new_book_id)

        except Exception as e:
            print(f"An unexpected error has occurred: {e}")
    
    def del_book(self):
        try:
            book_id = input('Enter book ID: ').strip()
            if not book_id:
                print('No book ID provided')
                return
            
            result = self.book_svc.del_book(book_id)

            if result:
                print('Book deleted successfully')
            else:
                print('Book not found')
        except Exception as e:
            print(f"Something went wrong!: {e}")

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
            print(f'Rating Count: {existing_book.ratings_count}')
            print(f'Language: {existing_book.language}')
            print(f'Format: {existing_book.format}')
            print(f'In Print: {existing_book.in_print}')
            print(f'Sales Millions: {existing_book.sales_millions}')
            print(f'Last Checkout: {existing_book.last_checkout}')
            print(f'Available: {existing_book.available}')
            
            # Ask which field to update
            print('\nWhich field would you like to update?')
            print('Options: title, author, genre, publication_year, page_count, ' \
                'price_usd, publisher, average_rating, ratings_count, language, ' \
                'format, in_print, sales_millions, last_checkout, available')
            
            field = input('Enter field name: ').strip().lower()
            
            if field not in ['title', 'author', 'genre', 'publication_year', 
                            'page_count', 'price_usd', 'publisher', 'average_rating',
                            'ratings_count', 'language', 'format', 'in_print', 
                            'sales_millions', 'last_checkout', 'available']:
                print('Invalid field name')
                return
            
            new_value = input(f'Enter new value for {field}: ').strip()
            
            # Type conversion based on field
            if field in ['publication_year', 'page_count', 'ratings_count']:
                new_value = int(new_value) if new_value else None
            elif field in ['price_usd', 'average_rating', 'sales_millions']:
                new_value = float(new_value) if new_value else None
            elif field in ['in_print', 'available']:
                new_value = bool(new_value)
            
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

if __name__ == "__main__":
    generate_books()
    repo = BookRepository('books.json')
    book_service = BookService(repo)
    book_analytics_service = BookAnalyticsService()
    repl = BookREPL(book_service, book_analytics_service)
    repl.start()