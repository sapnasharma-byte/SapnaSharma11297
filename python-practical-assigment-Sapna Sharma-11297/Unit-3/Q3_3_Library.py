
from datetime import date, timedelta


# 1. Book Class
class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("ISBN must contain 13 digits.")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


# 2. Member Class
class Member:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0

    def display_info(self):
        print("\nMember ID:", self.emp_id)
        print("Name:", self.name)
        print("Borrowed Books:", len(self.borrowed_books))
        print("Fine Balance: Rs.", self.fine_balance)


# 3. Library Class
class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.members = {}
        self.transactions = []
        self.fine_per_day = 5

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")
        cls.loan_days = days

    def add_book(self, book):
        for existing in self.books:
            if existing.isbn == book.isbn:
                print("Book already exists.")
                return

        self.books.append(book)
        print("Book added successfully.")

    def add_member(self, member):
        if member.emp_id in self.members:
            print("Member already exists.")
            return

        self.members[member.emp_id] = member
        print("Member registered successfully.")

    def search_book(self, keyword):
        found = False

        for book in self.books:
            if (keyword.lower() in book.title.lower()
                    or keyword.lower() in book.author.lower()):

                print(book.title, "-", book.author,
                      "| Available:", book.available)
                found = True

        if not found:
            print("No book found.")

    def issue_book(self, isbn, emp_id):
        if emp_id not in self.members:
            print("Error: Member not found.")
            return

        member = self.members[emp_id]

        if len(member.borrowed_books) >= 3:
            print("Error: Borrowing limit reached.")
            return

        for book in self.books:
            if book.isbn == isbn:

                if not book.available:
                    print("Error: Book is unavailable.")
                    return

                book.available = False

                due_date = date.today() + timedelta(
                    days=Library.loan_days
                )

                member.borrowed_books.append(
                    {"book": book, "due_date": due_date}
                )

                self.transactions.append(
                    member.name + " issued " + book.title
                )

                print("Book issued successfully.")
                print("Due Date:", due_date)
                return

        print("Error: Book not found.")

    def return_book(self, isbn, emp_id):
        if emp_id not in self.members:
            print("Error: Member not found.")
            return

        member = self.members[emp_id]

        for record in member.borrowed_books:
            book = record["book"]

            if book.isbn == isbn:

                today = date.today()
                due_date = record["due_date"]

                late_days = max(0, (today - due_date).days)
                fine = late_days * self.fine_per_day

                member.fine_balance += fine
                member.borrowed_books.remove(record)
                book.available = True

                self.transactions.append(
                    member.name + " returned " + book.title
                )

                print("Book returned successfully.")
                print("Late Days:", late_days)
                print("Fine: Rs.", fine)
                return

        print("Error: Member has not borrowed this book.")

    def show_transactions(self):
        print("\n===== TRANSACTION HISTORY =====")

        for transaction in self.transactions:
            print(transaction)

        if not self.transactions:
            print("No transactions available.")


# Main Program
library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Display Member Information")
    print("7. Transaction History")
    print("8. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            isbn = input("Enter ISBN: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author: ")

            book = Book(isbn, title, author)
            library.add_book(book)

        elif choice == "2":
            emp_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")

            member = Member(emp_id, name)
            library.add_member(member)

        elif choice == "3":
            keyword = input("Enter title or author: ")
            library.search_book(keyword)

        elif choice == "4":
            isbn = input("Enter ISBN: ")
            emp_id = input("Enter Member ID: ")
            library.issue_book(isbn, emp_id)

        elif choice == "5":
            isbn = input("Enter ISBN: ")
            emp_id = input("Enter Member ID: ")
            library.return_book(isbn, emp_id)

        elif choice == "6":
            emp_id = input("Enter Member ID: ")

            if emp_id in library.members:
                library.members[emp_id].display_info()
            else:
                print("Member not found.")

        elif choice == "7":
            library.show_transactions()

        elif choice == "8":
            print("Thank you!")
            break

        else:
            print("Invalid choice.")

    except ValueError as error:
        print("Error:", error)
