class Book_ebg:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def display_book_ebg(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)
        print()

book1_ebg = Book_ebg("Python Programming", "John Smith", 2022)
book2_ebg = Book_ebg("Data Science Basics", "Jane Doe", 2021)
book3_ebg = Book_ebg("Web Development", "Mike Johnson", 2023)

book1_ebg.display_book_ebg()
book2_ebg.display_book_ebg()
book3_ebg.display_book_ebg()
