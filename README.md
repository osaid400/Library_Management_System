# Library Management System (Python)

A beginner-friendly console-based **Library Management System** built using Python. This project demonstrates menu-driven programming, JSON file handling, functions, input validation, exception handling, and CRUD (Create, Read, Update, Delete) operations for managing library books.

---

## Features

* Add New Books
* View All Books
* Search Books by ID
* Search Books by Title
* Borrow Books
* Return Borrowed Books
* Delete Books
* Store Library Data Using JSON
* Prevent Duplicate Book IDs
* Input Validation
* Exception Handling

---

## Technologies Used

* Python 3
* JSON

---

## Project Structure

```text
Library-Management-System/
│
├── Library Management System.py
├── books.json
└── README.md
```

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/osaid400/Library-Management-System.git
```

### 2. Navigate to the project folder

```bash
cd Library-Management-System
```

### 3. Run the program

```bash
python "Library Management System.py"
```

---

# Example Outputs

## Main Menu

```text
============ Welcome to Library Management System =============

=============== Select the Option ===============
1. Add Book
2. View Books
3. Search Book
4. Borrow Book
5. Return Book
6. Delete Book
0. Exit
=================================================
```

---

## View Books

```text
====================================================================================================
Book ID       Book Title                               Author                 Availability
====================================================================================================
1001          Atomic Habits                            James Clear            Available
1002          Rich Dad Poor Dad                        Robert Kiyosaki        Available
1003          The Psychology of Money                  Morgan Housel          Available
1006          Think and Grow Rich                      Napoleon Hill          Borrowed
====================================================================================================
```

---

## Add Book

```text
Enter the Book ID: 1010
Enter the Book Title: Clean Code
Enter the Author Name: Robert C. Martin

Book Added Successfully!
```

---

## Search Book by ID

```text
1. Search by ID
2. Search by Title

Enter your choice: 1

Enter the Book ID: 1003

====================================================================================================
Book ID       Book Title                               Author                 Availability
====================================================================================================
1003          The Psychology of Money                  Morgan Housel          Available
----------------------------------------------------------------------------------------------------
```

---

## Search Book by Title

```text
1. Search by ID
2. Search by Title

Enter your choice: 2

Enter the Book Title: Atomic

====================================================================================================
Book ID       Book Title                               Author                 Availability
====================================================================================================
1001          Atomic Habits                            James Clear            Available
----------------------------------------------------------------------------------------------------
```

---

## Borrow Book

```text
Enter the Book ID: 1002

Book Borrowed Successfully!
```

---

## Return Book

```text
Enter the Book ID: 1006

Book Returned Successfully!
```

---

## Delete Book

```text
Enter the Book ID: 1005

Are you sure? (y/n): y

Book Deleted Successfully!
```

---

## Invalid Book Search

```text
Enter the Book ID: 9999

Book Not Found!
```

---

## Concepts Practiced

* Functions
* Lists and Dictionaries
* JSON File Handling
* Loading and Saving Data
* CRUD Operations
* Conditional Statements
* Loops
* Menu-Driven Programming
* Input Validation
* Exception Handling
* Searching Records
* Code Reusability

---

## Future Improvements

* Book Issue & Return Dates
* Fine Calculation for Late Returns
* Member Management System
* Book Categories
* Update Book Details
* Transaction History
* SQLite Database Integration
* Object-Oriented Programming (OOP) Version

---

## Author

**Muhammad Abdullah Farooq**

GitHub: https://github.com/osaid400
