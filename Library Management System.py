# LIBRARY MANAGEMENT SYSTEM WITH FINE & DUE DATE TRACKING
# Author: Muhammad Abdullah Farooq
# Language: Python

from datetime import datetime, timedelta
import json
import os
import sys

# Global Configurations
FINE_PER_DAY = 100.0
BORROW_PERIOD_DAYS = 7
DATE_FORMAT = "%d-%m-%y"  


class Book:
    def __init__(self, book_id, title, author, category, available=True, issue_date=None, due_date=None):
        self.book_id = int(book_id)
        self.title = str(title).strip()
        self.author = str(author).strip()
        self.category = str(category).strip()
        self.__available = bool(available)
        self.issue_date = issue_date  
        self.due_date = due_date 

    def to_dict(self):
        return {
            "Book ID": self.book_id,
            "Title": self.title,
            "Author": self.author,
            "Category": self.category,
            "Available": self.__available,
            "Issue Date": self.issue_date,
            "Due Date": self.due_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            book_id=data.get("Book ID"),
            title=data.get("Title"),
            author=data.get("Author"),
            category=data.get("Category"),
            available=data.get("Available", True),
            issue_date=data.get("Issue Date"),
            due_date=data.get("Due Date"),
        )

    def is_available(self):
        return self.__available

    def borrow(self):
        if self.__available:
            self.__available = False
            today = datetime.now().date()
            due = today + timedelta(days=BORROW_PERIOD_DAYS)

            self.issue_date = today.strftime(DATE_FORMAT)
            self.due_date = due.strftime(DATE_FORMAT)
            return True
        return False

    def calculate_fine(self):
        if self.__available or not self.due_date:
            return 0.0, 0

        due_dt = datetime.strptime(self.due_date, DATE_FORMAT).date()
        today = datetime.now().date()

        if today > due_dt:
            overdue_days = (today - due_dt).days
            fine_amount = overdue_days * FINE_PER_DAY
            return fine_amount, overdue_days

        return 0.0, 0

    def return_book(self):
        if not self.__available:
            fine_amount, overdue_days = self.calculate_fine()
            self.__available = True
            self.issue_date = None
            self.due_date = None
            return True, fine_amount, overdue_days
        return False, 0.0, 0

    def __str__(self):
        status = "Available" if self.__available else "Borrowed"
        due_str = self.due_date if self.due_date else "N/A"
        return f"{self.book_id:<8} {self.title:<32} {self.author:<20} {self.category:<15} {status:<12} {due_str:<12}"


class LibraryManager:

    def __init__(self, filename="books_with_dates.json"):
        self.filename = filename
        self.books = []
        self.load_books()

        if not self.books:
            initial_books = [
                Book(101, "Python Crash Course", "Eric Matthes", "Programming"),
                Book(102, "Clean Code", "Robert C. Martin", "Programming"),
                Book(103, "Atomic Habits", "James Clear", "Self Help"),
                Book(104, "The Alchemist", "Paulo Coelho", "Fiction"),
                Book(105, "Rich Dad Poor Dad", "Robert Kiyosaki", "Finance"),
                Book(106, "Deep Work", "Cal Newport", "Productivity"),
                Book(107, "The Pragmatic Programmer", "Andrew Hunt", "Programming"),
                Book(108, "Grit", "Angela Duckworth", "Self Help"),
                Book(109, "The Lean Startup", "Eric Ries", "Business"),
                Book(110, "Thinking, Fast and Slow", "Daniel Kahneman", "Psychology"),
            ]

            self.books = initial_books
            self.save_books()

    def load_books(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)
                    self.books = [Book.from_dict(item) for item in data]
            except (json.JSONDecodeError, ValueError, OSError):
                self.books = []
        else:
            self.books = []

    def save_books(self):
        with open(self.filename, "w") as file:
            json.dump([book.to_dict() for book in self.books], file, indent=4)

    def _find_by_id(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def _print_header(self):
        print("=" * 115)
        print(
            f"{'Book ID':<8} {'Book Title':<32} {'Author':<20} {'Category':<15} {'Status':<12} {'Due Date':<12}"
        )
        print("=" * 115)

    def add_book(self):
        try:
            book_id = int(input("Enter Book ID: "))
        except ValueError:
            print("Invalid Book ID! Please enter a number.")
            return

        if book_id <= 0:
            print("Book ID must be greater than zero!")
            return

        if self._find_by_id(book_id):
            print("Book ID already exists!")
            return

        title = input("Enter Book Title: ").strip()
        if not title:
            print("Book Title cannot be empty!")
            return

        author = input("Enter Author Name: ").strip()
        if not author:
            print("Author Name cannot be empty!")
            return

        category = input("Enter Category: ").strip()
        if not category:
            category = "General"

        new_book = Book(book_id, title, author, category)
        self.books.append(new_book)
        self.save_books()
        print("Book Added Successfully!")

    def view_books(self):
        if not self.books:
            print("No books available in the library!")
            return

        self.books.sort(key=lambda b: b.book_id)
        self._print_header()
        for book in self.books:
            print(book)
        print("=" * 115)

    def view_available_books(self):
        available_books = [b for b in self.books if b.is_available()]
        if not available_books:
            print("No available books at the moment.")
            return

        available_books.sort(key=lambda b: b.book_id)
        print("="*49,"Available Books","="*49 )
        self._print_header()
        for book in available_books:
            print(book)
        print("=" * 115)

    def view_borrowed_books(self):
        borrowed_books = [b for b in self.books if not b.is_available()]
        if not borrowed_books:
            print("No books are currently borrowed.")
            return

        borrowed_books.sort(key=lambda b: b.book_id)
        print()
        print("="*49,"Borrowed Books","="*50 )
        self._print_header()
        for book in borrowed_books:
            print(book)
        print("=" * 115)

    def search_book(self):
        print("\n" + "-" * 40)
        print("1. Search by ID")
        print("2. Search by Title")
        print("3. Search by Author")
        print("4. Search by Category")
        print("-" * 40)

        try:
            choice = int(input("Enter your choice (1-4): "))
        except ValueError:
            print("Invalid Choice!")
            return

        results = []

        if choice == 1:
            try:
                search_id = int(input("Enter Book ID: "))
            except ValueError:
                print("Invalid Book ID!")
                return
            book = self._find_by_id(search_id)
            if book:
                results.append(book)

        elif choice == 2:
            query = input("Enter Book Title: ").strip().lower()
            if query:
                results = [b for b in self.books if query in b.title.lower()]

        elif choice == 3:
            query = input("Enter Author Name: ").strip().lower()
            if query:
                results = [b for b in self.books if query in b.author.lower()]

        elif choice == 4:
            query = input("Enter Category: ").strip().lower()
            if query:
                results = [b for b in self.books if query in b.category.lower()]

        else:
            print("Invalid Choice!")
            return

        if not results:
            print("No matching books found!")
            return

        self._print_header()
        for book in results:
            print(book)
        print("=" * 115)

    def borrow_book(self):
        try:
            book_id = int(input("Enter Book ID to Borrow: "))
        except ValueError:
            print("Invalid Book ID!")
            return

        book = self._find_by_id(book_id)
        if not book:
            print("Book Not Found!")
            return

        if book.borrow():
            self.save_books()
            print("\n-------------------------------------------------")
            print(f"Success! You have borrowed '{book.title}'.")
            print(f"Issue Date : {book.issue_date}")
            print(f"Due Date   : {book.due_date} (Allowed period: {BORROW_PERIOD_DAYS} days)")
            print(f"Note       : Late fine is Rs. {FINE_PER_DAY:.0f}/day after Due Date.")
            print("-------------------------------------------------")
        else:
            print(f"Sorry, '{book.title}' is currently borrowed by someone else.")

    def return_book(self):
        try:
            book_id = int(input("Enter Book ID to Return: "))
        except ValueError:
            print("Invalid Book ID!")
            return

        book = self._find_by_id(book_id)
        if not book:
            print("Book Not Found!")
            return

        if not book.is_available():
            # Calculate fine before returning
            fine_amount, overdue_days = book.calculate_fine()
            due_date = book.due_date

            success, fine, days = book.return_book()
            self.save_books()

            print("\n-------------------------------------------------")
            print(f"Success! '{book.title}' has been returned.")
            print(f"Due Date was : {due_date}")

            if fine_amount > 0:
                print(f"Status       : OVERDUE BY {overdue_days} DAYS!")
                print(f"Late Fine    : Rs. {fine_amount:,.2f} (Rs. {FINE_PER_DAY:.0f}/day)")
                print("Please collect the fine payment from the borrower.")
            else:
                print("Status       : Returned On-Time (No Fine)")
            print("-------------------------------------------------")
        else:
            print(f"'{book.title}' was not borrowed!")

    def update_book(self):
        try:
            book_id = int(input("Enter Book ID to Update: "))
        except ValueError:
            print("Invalid Book ID!")
            return

        book = self._find_by_id(book_id)
        if not book:
            print("Book Not Found!")
            return

        print("\nLeave field empty to keep current value.")
        new_title = input(f"Enter New Title (Current: {book.title}): ").strip()
        new_author = input(f"Enter New Author (Current: {book.author}): ").strip()
        new_category = input(f"Enter New Category (Current: {book.category}): ").strip()

        if new_title:
            book.title = new_title
        if new_author:
            book.author = new_author
        if new_category:
            book.category = new_category

        self.save_books()
        print("Book Updated Successfully!")

    def check_overdue_books(self):
        overdue_books = []
        for book in self.books:
            if not book.is_available():
                fine, days = book.calculate_fine()
                if days > 0:
                    overdue_books.append((book, fine, days))

        if not overdue_books:
            print("\nGood News! There are currently no overdue books.")
            return

        print("\n========================= OVERDUE BOOKS REPORT =========================")
        print(
            f"{'ID':<6} {'Book Title':<30} {'Due Date':<12} {'Days Late':<10} {'Fine (PKR)':<12}"
        )
        print("========================================================================")
        for book, fine, days in overdue_books:
            print(
                f"{book.book_id:<6} {book.title:<30} {book.due_date:<12} {days:<10} Rs. {fine:,.2f}"
            )
        print("========================================================================")

    def delete_book(self):
        try:
            book_id = int(input("Enter Book ID to Delete: "))
        except ValueError:
            print("Invalid Book ID!")
            return

        book = self._find_by_id(book_id)
        if not book:
            print("Book Not Found!")
            return

        confirm = (
            input(f"Are you sure you want to delete '{book.title}'? (y/n): ")
            .strip()
            .lower()
        )

        if not book.is_available():
            print("Cannot delete a borrowed book!")
            return

        if confirm == "y":
            self.books.remove(book)
            self.save_books()
            print("Book Deleted Successfully!")
        else:
            print("Delete request cancelled.")


def main():
    print("============ Welcome to Library Management System =============")
    library = LibraryManager()

    while True:
        print("\n=============== Select Option (0-7) ===============")
        print("1. Add Book")
        print("2. View All Books")
        print("3. View Available Books")
        print("4. View Borrowed Books")
        print("5. Search Book")
        print("6. Borrow Book (Sets Issue & Due Date)")
        print("7. Return Book (Calculates Late Fine)")
        print("8. Overdue Books & Fine Report")
        print("9. Update Book")
        print("10. Delete Book")
        print("0. Exit")
        print("=================================================")

        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Invalid Choice! Please enter a number.")
            continue

        if choice == 1:
            library.add_book()
        elif choice == 2:
            library.view_books()
        elif choice == 3:
            library.view_available_books()
        elif choice == 4:
            library.view_borrowed_books()
        elif choice == 5:
            library.search_book()
        elif choice == 6:
            library.borrow_book()
        elif choice == 7:
            library.return_book()
        elif choice == 8:
            library.check_overdue_books()
        elif choice == 9:
            library.update_book()
        elif choice == 10:
            library.delete_book()
        elif choice == 0:
            print("\nThank you for using Library Management System. Good Bye!")
            sys.exit()
        else:
            print("Invalid Choice! Choose between 0 to 10.")

if __name__ == "__main__":
    main()