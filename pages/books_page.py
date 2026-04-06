
class BooksPage:
    URL = "https://demoqa.com/books"

    def __init__(self, page):
        self.page = page

    def goto(self):
        self.page.goto(self.URL)
        self.page.wait_for_selector("#searchBox")

    def search(self, query):
        self.page.fill("#searchBox", query)
        self.page.wait_for_timeout(1000)

    def list_books(self):
        """
        Returns a list of dictionaries:
        [ 
          {"title": ..., "author": ..., "publisher": ...},
          ...
        ]
        
        """

        rows = self.page.query_selector_all("table tbody tr")
        Book_list = []
        for row in rows:
            tds = row.query_selector_all("td")
            if len(tds) >= 4:
                # tds[1]: Title, tds[2]: Author, tds[3]: Publisher
                title = tds[1].inner_text().strip()
                author = tds[2].inner_text().strip()
                publisher = tds[3].inner_text().strip()
                Book_list.append({
                    "title": title,
                    "author": author,
                    "publisher": publisher
                })

        return Book_list
    
    def print_books(self):
        """ Helper: Print out all books, line by line """
        for book in self.list_books():
            print(f"{book['title']} | {book['author']} | {book['publisher']}")

