import requests

class BookStoreAPI:
    BASE_URL = "https://demoqa.com/BookStore/v1"

    def get_books(self):
        r = requests.get(f"{self.BASE_URL}/Books")
        r.raise_for_status()
        return r.json()["books"]

    def get_book(self, isbn):
        r = requests.get(f"{self.BASE_URL}/Book?ISBN={isbn}")
        r.raise_for_status()
        return r.json()
