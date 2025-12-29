from book import Book
from user import User
from loan import Loan

class Library:
    def __init__(self):
        self.books = []
        self.users = []
        self.loans = []

    def add_book(self, title, author, category):
        book = Book(title, author, category)
        self.books.append(book)

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.is_available:
                    self.books.remove(book)
                    return
                else:
                    return
        return

    def add_user(self, name):
        user = User(name)
        self.users.append(user)

    def borrow_book(self, title, user_name):
        user = next((u for u in self.users if u.name == user_name), None)
        book = next((b for b in self.books if b.title == title), None)
        if not user or not book or not book.is_available:
            return
        loan = Loan(book, user)
        self.loans.append(loan)
        user.loans.append(loan)

    def return_book(self, title, user_name):
        loan = next((l for l in self.loans if l.book.title == title and l.user.name == user_name), None)
        if loan:
            loan.return_book()
            self.loans.remove(loan)

    def show_status(self):
        print("Livres:")
        for book in self.books:
            print(book)
        print("\nUtilisateurs:")
        for user in self.users:
            print(user)
        print("\nEmprunts actifs:")
        for loan in self.loans:
            print(loan)
