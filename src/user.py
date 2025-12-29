class User:
    def __init__(self, name):
        self.name = name
        self.loans = []

    def __str__(self):
        return f"Utilisateur: {self.name}, Emprunts: {len(self.loans)}"
