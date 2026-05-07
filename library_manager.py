import json
import os

# ---------------- BOOK CLASS ---------------- #

class Book:
    def __init__(self, book_id, title, author, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity
        self.issued = 0

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "quantity": self.quantity,
            "issued": self.issued
        }

# ---------------- LIBRARY CLASS ---------------- #

class Library:
    def __init__(self):
        self.books = {}
        self.file_name = "library_data.json"
        self.load_data()

    # Add Book
    def add_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            print("Book ID already exists.")
            return

        title = input("Enter Title: ")
        author = input("Enter Author: ")
        quantity = int(input("Enter Quantity: "))

        book = Book(book_id, title, author, quantity)
        self.books[book_id] = book

        self.save_data()
        print("Book Added Successfully.")

    # Search Book
    def search_book(self):
        keyword = input("Enter title or author: ").lower()

        found = False

        for book in self.books.values():
            if keyword in book.title.lower() or keyword in book.author.lower():
                self.display_book(book)
                found = True

        if not found:
            print("No book found.")

    # Issue Book
    def issue_book(self):
        book_id = input("Enter Book ID to issue: ")

        if book_id in self.books:
            book = self.books[book_id]

            if book.quantity > 0:
                book.quantity -= 1
                book.issued += 1
                self.save_data()
                print("Book Issued.")
            else:
                print("Book Out of Stock.")
        else:
            print("Book not found.")

    # Return Book
    def return_book(self):
        book_id = input("Enter Book ID to return: ")

        if book_id in self.books:
            book = self.books[book_id]
            book.quantity += 1
            self.save_data()
            print("Book Returned.")
        else:
            print("Book not found.")

    # Display Single Book
    def display_book(self, book):
        print("\n----------------------")
        print(f"ID: {book.book_id}")
        print(f"Title: {book.title}")
        print(f"Author: {book.author}")
        print(f"Available Quantity: {book.quantity}")
        print(f"Issued Count: {book.issued}")
        print("----------------------")

    # Report
    def generate_report(self):
        print("\n===== LIBRARY REPORT =====")

        total_books = len(self.books)
        total_issued = 0

        for book in self.books.values():
            total_issued += book.issued
            self.display_book(book)

        print(f"\nTotal Books: {total_books}")
        print(f"Total Issued Books: {total_issued}")

    # Save Data
    def save_data(self):
        data = {}

        for book_id, book in self.books.items():
            data[book_id] = book.to_dict()

        with open(self.file_name, "w") as file:
            json.dump(data, file, indent=4)

    # Load Data
    def load_data(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                data = json.load(file)

                for book_id, details in data.items():
                    book = Book(
                        details["book_id"],
                        details["title"],
                        details["author"],
                        details["quantity"]
                    )

                    book.issued = details["issued"]
                    self.books[book_id] = book

# ---------------- MAIN MENU ---------------- #

library = Library()

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Generate Report")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.search_book()

    elif choice == "3":
        library.issue_book()

    elif choice == "4":
        library.return_book()

    elif choice == "5":
        library.generate_report()

    elif choice == "6":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice.")