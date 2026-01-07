# 1. Delegation
#       When a class delegates some work to another class instead of doing it itself.
#       Example: Car class delegating engine-related tasks to Engine class.

class Engine:
    def start(self):
        print("Engine starting...")

class Car:
    def __init__(self):
        self.engine = Engine()  # Delegation
    def start_car(self):
        self.engine.start()     # Delegating task

c = Car()
c.start_car()




# 2. Containership (Composition)
#        When an object contains another object as part of itself.
#        Example: Library contains multiple Book objects.

class Book:
    def __init__(self, title):
        self.title = title

class Library:
    def __init__(self):
        self.books = []  # Library contains books

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        for book in self.books:
            print(book.title)

b1 = Book("Python")
b2 = Book("Java")
lib = Library()
lib.add_book(b1)
lib.add_book(b2)
lib.show_books()
