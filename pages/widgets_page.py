class WidgetsPage:
    def __init__(self, page):
        self.page = page

    def expand_widgets_menu(self):
        self.page.click("div.header-wrapper:has-text('Widgets')")
        # Wait for submenu items to be visible (Accordian is always first)
        self.page.wait_for_selector("li.btn:has-text('Accordian')")

    def open_accordian(self):
        self.page.click("li.btn:has-text('Accordian')")
        self.page.wait_for_selector("h1.text-center:has-text('Accordian')")

    def open_auto_complete(self):
        self.page.click("li.btn:has-text('Auto Complete')")
        self.page.wait_for_selector("h1.text-center:has-text('Auto Complete')")
        # self.page.wait_for_selector("#autoCompleteContainer")
        # self.page.wait_for_selector("div.main-header:has-text('Auto Complete')")

    def open_date_picker(self):
        self.page.click("li.btn:has-text('Date Picker')")
        self.page.wait_for_selector("h1.text-center:has-text('Date Picker')")

    def open_slider(self):
        self.page.click("li.btn:has-text('Slider')")
        self.page.wait_for_selector("h1.text-center:has-text('Slider')")

    def open_progress_bar(self):
        self.page.click("li.btn:has-text('Progress Bar')")
        self.page.wait_for_selector("h1.text-center:has-text('Progress Bar')")

    def open_tabs(self):
        self.page.click("li.btn:has-text('Tabs')")
        self.page.wait_for_selector("h1.text-center:has-text('Tabs')")

    def open_tool_tips(self):
        self.page.click("li.btn:has-text('Tool Tips')")
        self.page.wait_for_selector("h1.text-center:has-text('Tool Tips')")

    def open_menu(self):
        self.page.click("li.btn:has-text('Menu')")
        self.page.wait_for_selector("h1.text-center:has-text('Menu')")

    def open_select_menu(self):
        self.page.click("li.btn:has-text('Select Menu')")
        self.page.wait_for_selector("h1.text-center:has-text('Select Menu')")