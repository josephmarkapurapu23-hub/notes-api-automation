import json
import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright


@pytest.fixture(scope = "session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless= False)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

@pytest.fixture(scope = "session")
def credentials():
    path = Path(__file__).parent / "config" / "credentials.json"
    with open(path) as f:
        data = json.load(f)
    return data
    
