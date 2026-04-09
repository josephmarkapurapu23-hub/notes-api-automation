import pytest
from pages.login_page import LoginPage
from pages.widgets_page import WidgetsPage

@pytest.mark.sanity
def test_widgets_sanity(page):
    login = LoginPage(page)
    login.goto()
    login.login("testuser", "Test@123")
    
    widgets = WidgetsPage(page)
    widgets.expand_widgets_menu()
    widgets.open_accordian()
    assert page.locator("#accordianContainer").is_visible()

@pytest.mark.sanity
def test_widgets_auto_complete_sanity(page):
    login = LoginPage(page)
    login.goto()
    login.login("testuser", "Test@123")

    widgets = WidgetsPage(page)
    widgets.expand_widgets_menu()
    widgets.open_auto_complete()
    assert page.locator("#autoCompleteContainer").is_visible()

@pytest.mark.sanity
def test_widget_menu_sanity(page):
    login = LoginPage(page)
    login.goto()
    login.login("testuser", "Test@123")

    widgets = WidgetsPage(page)
    widgets.expand_widgets_menu()
    widgets.open_menu()
    assert page.locator("#menuContainer").is_visible()

    # widgets.open_auto_complete()
    # widgets.open_menu()
    # widgets.open_progress_bar()
    # widgets.open_slider()
    # widgets.open_tabs()
    # widgets.open_tool_tips()
    # widgets.open_date_picker()
    # widgets.open_select_menu()
  
    


