# pages/forms_page.py

class FormsPage:
    URL = "https://demoqa.com/automation-practice-form"

    def __init__(self, page):
        self.page = page

    def goto(self):
        self.page.goto(self.URL)
        self.page.wait_for_selector("#userForm")

    def fill_form(
        self,
        first_name="John",
        last_name="Doe",
        email="john.doe@example.com",
        gender="Male",           # "Male", "Female", "Other"
        mobile="1234567890",
        date_of_birth="17 May 1993",  # Format: "17 May 1993"
        subjects=None,
        hobbies=None,
        address="123 Main St",
        state="NCR",
        city="Delhi"
    ):
        if subjects is None:
            subjects = ["Maths"]
        if hobbies is None:
            hobbies = ["Sports"]

        self.page.fill("#firstName", first_name)
        self.page.fill("#lastName", last_name)
        self.page.fill("#userEmail", email)

        # Select gender radio
        self.page.click(f"//label[text()='{gender}']")

        self.page.fill("#userNumber", mobile)

        # Pick DOB (simplest way: overwrite input, then press Enter)
        self.page.click("#dateOfBirthInput")
        self.page.fill("#dateOfBirthInput", date_of_birth)
        self.page.keyboard.press("Enter")

        # Fill subjects
        for subject in subjects:
            self.page.fill("#subjectsInput", subject)
            self.page.keyboard.press("Enter")

        # Select hobbies
        for hobby in hobbies:
            self.page.click(f"//label[text()='{hobby}']")

        self.page.fill("#currentAddress", address)

        # Select state (autocomplete)
        self.page.click("#state")
        self.page.click(f"//div[text()='{state}']")

        self.page.click("#city")
        self.page.click(f"//div[text()='{city}']")

    def submit(self):
        self.page.click("#submit")

    def modal_result(self):
        self.page.wait_for_selector(".modal-content")
        return self.page.inner_text(".modal-content")