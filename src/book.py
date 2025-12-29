class Book:
    def __init__(self, title, author, category):
        self.title = title
        self.author = author
        self.category = category
        self.is_available = True

    def __str__(self):
        status = "Disponible" if self.is_available else "Emprunté"
        return f"'{self.title}' par {self.author} ({self.category}) - {status}"
