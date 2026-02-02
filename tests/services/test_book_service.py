import pytest
import src.services.book_service as book_service
from tests.mocks.mock_book_repository import MockBookRepo
from src.domain.book import Book

def test_get_all_books_positive():
    # AAA - arrange, act, assert
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    books = svc.get_all_books()
    assert len(books) == 1

def test_find_book_name_negative():
    name = 3
    repo = MockBookRepo()
    svc = book_service.BookService(repo)

    with pytest.raises(TypeError) as e:
        book = svc.find_book_by_name(name)
    assert str(e.value) == 'Please make sure you type a string, got something else'

def test_find_book_by_name_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    books = svc.find_book_by_name("Test")
    assert isinstance(books, list)

def test_add_book_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    book = Book("123", "Test Book", "Author")
    result = svc.add_book(book)
    assert isinstance(result, str)

def test_del_book_invalid_id_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(ValueError) as e:
        svc.del_book(123)
    assert str(e.value) == 'Book ID must not be empty or whitespace'

def test_del_book_empty_id():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(ValueError) as e:
        svc.del_book("   ")
    assert str(e.value) == 'Book ID must not be empty or whitespace'

def test_del_book_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    result = svc.del_book("123")
    assert isinstance(result, bool)

def test_update_book_invalid_id():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    book = Book("123", "Test", "Author")
    with pytest.raises(ValueError):
        svc.update_book("", book)

def test_update_book_invalid_book_type():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    with pytest.raises(TypeError) as e:
        svc.update_book("123", "not a book")
    assert str(e.value) == 'Expected a Book object, got something else'

def test_update_book_positive():
    repo = MockBookRepo()
    svc = book_service.BookService(repo)
    book = Book("123", "Updated", "Author")
    result = svc.update_book("123", book)
    assert isinstance(result, bool)