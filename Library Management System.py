# LIBRARY MANAGEMENT SYSTEM
# Author: Muhammad Abdullah Farooq
# Language: Python
# Level: Beginner

import json
import os
import sys

print("============ Welcome to Library Management System =============")

# ---------------- File Handling ----------------

def load_books():
    if os.path.exists("books.json"):
        with open("books.json", "r") as file:
            try:
                data = json.load(file)
            except (FileNotFoundError, json.JSONDecodeError):
                return []
        return data
    else:
        return []

def save_books():
    with open("books.json", "w") as file:
        json.dump(books, file, indent=4)

books = load_books()

if not books:
    books = [
        {"Title": "Atomic Habits", "Author": "James Clear", "Book ID": 1001, "Available": True},
        {"Title": "Rich Dad Poor Dad", "Author": "Robert Kiyosaki", "Book ID": 1002, "Available": True},
        {"Title": "The Psychology of Money", "Author": "Morgan Housel", "Book ID": 1003, "Available": True},
        {"Title": "Deep Work", "Author": "Cal Newport", "Book ID": 1004, "Available": True},
        {"Title": "The 7 Habits of Highly Effective People", "Author": "Stephen R. Covey", "Book ID": 1005, "Available": True},
        {"Title": "Think and Grow Rich", "Author": "Napoleon Hill", "Book ID": 1006, "Available": False},
        {"Title": "The Intelligent Investor", "Author": "Benjamin Graham", "Book ID": 1007, "Available": True},
        {"Title": "Zero to One", "Author": "Peter Thiel", "Book ID": 1008, "Available": True},
    ]
    save_books()
    
# Functions of Menu:

def add_book():
    try:
        Book_ID = int(input("Enter the Book ID: "))
    except ValueError:
        print("Invalid Book ID! Please enter a number.")
        return
    
    if Book_ID <= 0:
        print("Enter a valid Book ID!")
        return

    for book in books:
        if book["Book ID"] == Book_ID:
            print("Book ID already exists!")
            return

    Title = input("Enter the Book Title: ")
    Author = input("Enter the Author Name: ")

    Title = Title.strip()
    Author = Author.strip()

    if Title == "":
        print("Book Title cannot be empty!")
        return

    if Author == "":
        print("Author Name cannot be empty!")
        return


    new_book = {
        "Title": Title,
        "Author": Author,
        "Book ID": Book_ID,
        "Available": True
    }

    books.append(new_book)
    save_books()
    print("Book Added Successfully!")

def print_book(book):
    status = "Available" if book["Available"] else "Borrowed"
    print(f"{book['Book ID']:<10} {book['Title']:<40} {book['Author']:<25} {status}")

def view_books():
    if len(books) == 0:
        print("No books in the library!")
        return
    print("="*100)
    print("{:<13} {:<40} {:<15} {:>18} ".format("Book ID", "Book Title", "Author", "Availability"))
    print("="*100)
    for book in books:
        print_book(book)
    print("="*100)

def search_book():
    print("-"*40)
    print("1. Search by ID")
    print("2. Search by Title")
    print("-"*40)

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid choice! Please enter 1 or 2.")
        return

    if choice == 1:
        try:
            search = int(input("Enter the Book ID: "))
        except ValueError:
            print("Invalid Book ID! Please enter a number.")
            return

        found = False
        for book in books:
            if book["Book ID"] == search:
                print("="*100)
                print("{:<13} {:<40} {:<15} {:>18} ".format("Book ID", "Book Title", "Author", "Availability"))
                print("="*100)
                print_book(book)
                print("-"*100)
                found = True
                break

        if not found:
            print("Book Not Found!")

    elif choice == 2:
        search_title = input("Enter the Book Title: ").strip()
        if search_title == "":
            print("Title cannot be empty!")
            return

        found = False
        for book in books:
            if search_title.lower() in book["Title"].lower():
                print("="*100)
                print("{:<13} {:<40} {:<15} {:>18} ".format("Book ID", "Book Title", "Author", "Availability"))
                print("="*100)
                print_book(book)
                print("-"*100)
                found = True

        if not found:
            print("No matching books found!")

    else:
        print("Invalid choice! Please enter 1 or 2.")

def borrow_book():
    try:
        search = int(input("Enter the Book ID: "))
    except ValueError:
        print("Invalid Book ID! Please enter a number.")
        return

    found = False
    for book in books:
        if book["Book ID"] == search:
            found = True
            if book["Available"]:
                book["Available"] = False
                save_books()
                print("Book Borrowed Successfully!")
                break
            else:
                print("Book is already Borrowed!")
                break

    if not found:
        print("Book Not Found!")

def return_book():
    try:
        search = int(input("Enter the Book ID: "))
    except ValueError:
        print("Invalid Book ID! Please enter a number.")
        return

    found = False
    for book in books:
        if book["Book ID"] == search:
            found = True
            if not book["Available"]:
                book["Available"] = True 
                save_books()
                print("Book Returned Successfully!")
                break
            else:
                print("Book is already available!")
                break
    if not found:
        print("Book Not Found!")

def delete_book():
    try:
        search = int(input("Enter the Book ID: "))
    except ValueError:
        print("Invalid Book ID! Please enter a number.")
        return

    found = False

    confirm = input("Are you sure? (Y/N): ").strip().lower()

    if confirm != "y":
        print("Delete request cancelled!")
        return

    for book in books:
        if book["Book ID"] == search:
            books.remove(book)
            save_books()
            print("Book Deleted Successfully!")
            found = True
            break

    if not found:
        print("Book Not Found!")

while True:
    print()
    print("=============== Select the Option ===============")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("0. Exit")
    print("=================================================")

    try:
        choice = int(input("Enter the number: "))
    except ValueError:
        print("Invalid Choice! Please enter a number.")
        continue

    if choice == 1:
        add_book()
    elif choice == 2:
        view_books()
    elif choice == 3:
        search_book()
    elif choice == 4:
        borrow_book()
    elif choice == 5:
        return_book()
    elif choice == 6:
        delete_book()
    elif choice == 0:
        print("Good Bye!")
        print("Thanks for using Library Management System")
        sys.exit()
    else:
        print("Invalid Choice!")