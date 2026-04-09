from pages.login_page import LoginPage
from pages.widgets_page import WidgetsPage

def test_date_picker(page):
    login = LoginPage(page)
    login.goto()
    login.login("testuser", "Test@123")

    widgets = WidgetsPage(page)
    widgets.expand_widgets_menu()
    widgets.open_date_picker()
    assert page.query_selector("div.main-header:has-text('Date Picker')")