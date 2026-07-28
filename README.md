# Library Management System 

A beginner-friendly console-based **Library Management System** built using Python. This project demonstrates Object-Oriented Programming (OOP), JSON file handling, CRUD (Create, Read, Update, Delete) operations, menu-driven programming, due date tracking, and automatic late fine calculation.

---

## Features

* Add New Books
* View All Books
* View Available Books
* View Borrowed Books
* Search Books
  * By Book ID
  * By Title
  * By Author
  * By Category
* Update Book Details
* Borrow Books
* Return Books
* Automatic Issue Date & Due Date
* Automatic Late Fine Calculation
* Overdue Books & Fine Report
* Delete Books (Only if Available)
* Prevent Duplicate Book IDs
* Store Library Data Using JSON
* Input Validation
* Exception Handling

---

## Technologies Used

* Python 3
* JSON

---

## Concepts Covered

* Object-Oriented Programming (Classes & Objects)
* Encapsulation
* CRUD Operations
* JSON File Handling
* Functions
* Lists
* Dictionaries
* Loops
* Conditional Statements
* Exception Handling
* Data Validation
* Searching
* Sorting
* Helper Functions
* Date & Time Handling (`datetime`, `timedelta`)

---

## Project Structure

```text
Library-Management-System/
│
├── Library Management System.py
├── .gitignore
└── README.md
```

> **Note:** `books_with_dates.json` is created automatically when the program runs and stores library data locally. It is excluded from the repository using `.gitignore`.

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

=============== Select Option (0-7) ===============
1. Add Book
2. View All Books
3. View Available Books
4. View Borrowed Books
5. Search Book
6. Borrow Book (Sets Issue & Due Date)
7. Return Book (Calculates Late Fine)
8. Overdue Books & Fine Report
9. Delete Book
0. Exit
=================================================
```

---

## View Books

```text
===============================================================================================================
Book ID  Book Title                       Author               Category        Status       Due Date
===============================================================================================================
101      Python Crash Course              Eric Matthes         Programming     Available    N/A
102      Clean Code                       Robert C. Martin     Programming     Borrowed     20-07-26
103      Atomic Habits                    James Clear          Self Help       Available    N/A
===============================================================================================================
```

---

## Search Book

```text
----------------------------------------
1. Search by ID
2. Search by Title
3. Search by Author
4. Search by Category
----------------------------------------
```

---

## Borrow Book

```text
Enter Book ID to Borrow: 102

-------------------------------------------------
Success! You have borrowed 'Clean Code'.
Issue Date : 13-07-26
Due Date   : 20-07-26 (Allowed period: 7 days)
Note       : Late fine is Rs. 100/day after Due Date.
-------------------------------------------------
```

---

## Return Book (On Time)

```text
Enter Book ID to Return: 102

-------------------------------------------------
Success! 'Clean Code' has been returned.
Due Date was : 20-07-26
Status       : Returned On-Time (No Fine)
-------------------------------------------------
```

---

## Return Book (Late)

```text
Enter Book ID to Return: 102

-------------------------------------------------
Success! 'Clean Code' has been returned.
Due Date was : 20-07-26
Status       : OVERDUE BY 3 DAYS!
Late Fine    : Rs. 300.00 (Rs. 100/day)
Please collect the fine payment from the borrower.
-------------------------------------------------
```

---

## Overdue Books Report

```text
========================= OVERDUE BOOKS REPORT ==============================
ID     Book Title                    Due Date     Days    Late Fine (PKR)
=============================================================================
102    Clean Code                    20-07-26     3          Rs. 300.00
=============================================================================
```

---

## Delete Book

```text
Enter Book ID to Delete: 109

Are you sure you want to delete 'The Lean Startup'? (y/n): y

Book Deleted Successfully!
```

---

## Concepts Practiced

* Object-Oriented Programming (OOP)
* Encapsulation
* CRUD Operations
* JSON File Handling
* Date & Time Handling
* Automatic Due Date Calculation
* Late Fine Calculation
* Searching & Filtering Records
* Sorting Data
* Input Validation
* Exception Handling
* Menu-Driven Programming
* Code Reusability

---

## Future Improvements

* Member Management System
* Borrower Information
* Book Reservation System
* Book Renewal Feature
* ISBN Validation
* Transaction History
* Export Reports to CSV/Excel
* SQLite/MySQL Database Integration

---

## Author

**Muhammad Abdullah Farooq**

GitHub: https://github.com/osaid400
