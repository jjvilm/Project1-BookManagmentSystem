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
            book_id = input("Enter Book ID you'd like to update").strip()
            if not book_id:
                print('No book ID provided')
                return
            
            
        except:
            pass

if __name__ == "__main__":
    generate_books()
    repo = BookRepository('books.json')
    book_service = BookService(repo)
    book_analytics_service = BookAnalyticsService()
    repl = BookREPL(book_service, book_analytics_service)
    repl.start()