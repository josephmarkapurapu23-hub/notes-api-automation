class LoginPage:

    URL = "https://demoqa.com/login"

    def __init__(self, page):
        self.page = page
     
    def goto(self):
        self.page.goto(self.URL)
        self.page.wait_for_selector('#login')

    def login(self, username, password):
        self.page.fill('#userName', username)
        self.page.fill('#password', password)
        self.page.click('#login')
        self.page.wait_for_selector('#userName-value')

    
