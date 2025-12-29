from datetime import datetime

class Loan:
    def __init__(self, book, user):
        self.book = book
        self.user = user
        self.date = datetime.now()
        self.book.is_available = False

    def return_book(self):
        self.book.is_available = True
        self.user.loans.remove(self)

    def __str__(self):
        return f"'{self.book.title}' emprunté par {self.user.name} le {self.date.strftime('%Y-%m-%d %H:%M')}"
