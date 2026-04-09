from pages.login_page import LoginPage
from pages.widgets_page import WidgetsPage

def test_progress_bar(page):
    login = LoginPage(page)
    login.goto()
    login.login("testuser", "Test@123")

    widgets = WidgetsPage(page)
    widgets.expand_widgets_menu()
    widgets.open_progress_bar()
    assert page.query_selector("#progressBar")