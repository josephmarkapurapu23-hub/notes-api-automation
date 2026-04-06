from pages.login_page import LoginPage
from pages.books_page import BooksPage
from utils.api_client import BookStoreAPI

def test_login_and_validate_book_grid(page, credentials):
    # Login
    login = LoginPage(page)
    login.goto()
    login.login(credentials["username"], credentials["password"])
    assert page.is_visible("#userName-value")

    # Go to books, search, and scrape the grid
    books = BooksPage(page)
    books.goto()
    books.search("O'Reilly")
    all_books = books.list_books()
    print("Books in grid:")
    books.print_books()
    assert len(all_books) > 0
    # Example assert:
    assert any("O'Reilly Media" in b["publisher"] for b in all_books)

def test_books_api():
    # API direct test
    api = BookStoreAPI()
    books = api.get_books()
    print("API Books:")
    for b in books:
        print(f"{b['title']} | {b['author']} | {b['publisher']}")
    assert len(books) > 0

def test_ui_and_api_sync(page):
    api = BookStoreAPI()
    api_books = api.get_books()
    first_api_title = api_books[0]["title"]

    books_page = BooksPage(page)
    books_page.goto()
    books_page.search(first_api_title)
    ui_books = books_page.list_books()
    assert any(first_api_title == b["title"] for b in ui_books)