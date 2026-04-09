from datetime import datetime
import os   
from pages.forms_page import FormsPage

def test_fill_and_submit_form(page):
    form = FormsPage(page)
    form.goto()
    form.fill_form(
        first_name="Jose",
        last_name="Smith",
        email="jose.smith@example.com",
        gender="Male",
        mobile="9876543210",
        date_of_birth="10 May 1990",
        subjects=["Physics", "Chemistry"],
        hobbies=["Reading", "Music"],
        address="221B Baker Street",
        state="NCR",
        city="Delhi"
    )
    page.wait_for_timeout(300000)
    form.submit()
    result_modal = form.modal_result()
    assert "Thanks for submitting the form" in result_modal
    #page.wait_for_timeout(30000)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"E:\\python\\notes-api\\bookstore-automation\\screenshots\\form_result_{timestamp}.png"
    page.screenshot(path=filename, full_page=True)
    page.close()


    # Optionally print result_modal for debugging
    # print(result_modal)
    # No need to close the modal or the browser (pytest-playwright does this for you)