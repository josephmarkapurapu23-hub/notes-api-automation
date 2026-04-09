import json
import os
from datetime import datetime
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright

# Set your desired screenshot directory here
SCREENSHOT_DIR = r"E:\python\notes-api\bookstore-automation\screenshots"

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

@pytest.fixture(scope="session")
def credentials():
    path = Path(__file__).parent / "config" / "credentials.json"
    with open(path) as f:
        data = json.load(f)
    return data

# Hook so result is available to post-test fixtures
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach test result information for later use (by fixtures)."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture(autouse=True)
def screenshot_on_test_end(request, page):
    yield  # Run the test
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    # Build filename with test name/result/timestamp
    test_name = request.node.name
    # Try to determine pass/fail ("call" phase is the test function body)
    outcome = "unknown"
    if hasattr(request.node, "rep_call"):
        outcome = "passed" if request.node.rep_call.passed else "failed"
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{test_name}_{outcome}_{timestamp}.png"
    dest_path = os.path.join(SCREENSHOT_DIR, filename)
    page.screenshot(path=dest_path)