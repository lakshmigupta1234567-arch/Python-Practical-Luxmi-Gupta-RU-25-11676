
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 3
# Question: 3.3
# Program: OOP Library Management System

from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0


class Library:
    loan_days = 7

    def __init__(self):
        self.books = []
        self.members = []
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully")

    def add_member(self, member):
        self.members.append(member)

    def search_book(self, title):
        for book in self.books:
            if title.lower() in book.title.lower():
                print(book.title, "-", book.author)
                return
        print("Book not found")

    def issue_book(self, book, member):
        if not book.available:
            print("Book is not available")
            return

        if len(member.borrowed_books) >= 3:
            print("Borrowing limit reached")
            return

        book.available = False
        due_date = date.today() + timedelta(days=Library.loan_days)

        member.borrowed_books.append((book, due_date))
        self.transactions.append("Issued: " + book.title)

        print("Book issued successfully")
        print("Due Date:", due_date)

    def return_book(self, book, member):
        for item in member.borrowed_books:
            if item[0] == book:
                due_date = item[1]
                late_days = max(0, (date.today() - due_date).days)

                fine = late_days * 5
                member.fine_balance += fine

                member.borrowed_books.remove(item)
                book.available = True

                self.transactions.append("Returned: " + book.title)

                print("Book returned successfully")
                print("Fine:", fine)
                return

        print("This book was not borrowed by this member")


# Main Program
library = Library()

book1 = Book("1234567890123", "Python Programming", "John")
book2 = Book("9876543210123", "Java Basics", "Smith")

if Book.validate_isbn(book1.isbn):
    library.add_book(book1)

if Book.validate_isbn(book2.isbn):
    library.add_book(book2)

member1 = Member("Luxmi")
library.add_member(member1)

while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Search Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show Transactions")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        library.search_book(title)

    elif choice == "2":
        title = input("Enter book title: ")

        found = False
        for book in library.books:
            if book.title.lower() == title.lower():
                library.issue_book(book, member1)
                found = True
                break

        if not found:
            print("Book not found")

    elif choice == "3":
        title = input("Enter book title: ")

        found = False
        for book in library.books:
            if book.title.lower() == title.lower():
                library.return_book(book, member1)
                found = True
                break

        if not found:
            print("Book not found")

    elif choice == "4":
        print("\nTransaction History:")
        for transaction in library.transactions:
            print(transaction)

    elif choice == "5":
        print("Library System Closed")
        break

    else:
        print("Invalid Choice")
