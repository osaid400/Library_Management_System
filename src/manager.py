# src/manager.py

import json
import os
from datetime import datetime, timedelta
from src.models import Book, Member, Transaction

FINE_PER_DAY = 100.0
BORROW_PERIOD_DAYS = 7
MAX_BORROW_LIMIT = 3
DATE_FORMAT = "%d-%m-%y"


class LibraryManager:
    def __init__(
        self,
        books_file="data/books.json",
        members_file="data/members.json",
        txns_file="data/transactions.json",
    ):
        self.books_file = books_file
        self.members_file = members_file
        self.txns_file = txns_file

        self.books = []
        self.members = []
        self.transactions = []

        self._ensure_directories()
        self.load_all_data()

    def _ensure_directories(self):
        os.makedirs("data", exist_ok=True)
        os.makedirs("receipts/borrows", exist_ok=True)
        os.makedirs("receipts/returns", exist_ok=True)
        os.makedirs("receipts/fines", exist_ok=True)

    def load_all_data(self):
        self._load_books()
        self._load_members()
        self._load_transactions()

    def _load_books(self):
        if os.path.exists(self.books_file):
            try:
                with open(self.books_file, "r") as f:
                    self.books = [Book.from_dict(item) for item in json.load(f)]
            except Exception:
                self.books = []
        else:
            self.books = [
                Book(101, "Python Crash Course", "Eric Matthes", "Programming"),
                Book(102, "Clean Code", "Robert C. Martin", "Programming"),
                Book(103, "Atomic Habits", "James Clear", "Self Help"),
                Book(104, "The Alchemist", "Paulo Coelho", "Fiction"),
                Book(105, "Rich Dad Poor Dad", "Robert Kiyosaki", "Finance"),
            ]
            self.save_books()

    def _load_members(self):
        if os.path.exists(self.members_file):
            try:
                with open(self.members_file, "r") as f:
                    self.members = [Member.from_dict(item) for item in json.load(f)]
            except Exception:
                self.members = []
        else:
            self.members = [
                Member(1001, "Abdullah", "1234"),
                Member(1002, "Ali", "1234"),
            ]
            self.save_members()

    def _load_transactions(self):
        if os.path.exists(self.txns_file):
            try:
                with open(self.txns_file, "r") as f:
                    self.transactions = [
                        Transaction.from_dict(item) for item in json.load(f)
                    ]
            except Exception:
                self.transactions = []

    def save_books(self):
        with open(self.books_file, "w") as f:
            json.dump([b.to_dict() for b in self.books], f, indent=4)

    def save_members(self):
        with open(self.members_file, "w") as f:
            json.dump([m.to_dict() for m in self.members], f, indent=4)

    def save_transactions(self):
        with open(self.txns_file, "w") as f:
            json.dump([t.to_dict() for t in self.transactions], f, indent=4)

    def find_book(self, book_id):
        for b in self.books:
            if b.book_id == book_id:
                return b
        return None

    def find_member(self, member_id):
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    def authenticate_member(self, member_id, pin):
        member = self.find_member(member_id)
        if not member:
            return None, "Member ID not found!"

        if member.status == "Pending":
            return None, "Account In Process (Wait for Admin Approval)"

        if member.status == "Frozen":
            return None, "Account Frozen due to multiple failed PIN attempts! Contact Admin."

        if member.verify_pin(pin):
            member.failed_attempts = 0
            self.save_members()
            return member, "Login Successful!"
        else:
            member.failed_attempts += 1
            if member.failed_attempts >= 3:
                member.status = "Frozen"
                self.save_members()
                return None, "Account has been Frozen due to 3 wrong PIN attempts!"
            self.save_members()
            remaining = 3 - member.failed_attempts
            return None, f"Invalid PIN! Attempts remaining: {remaining}"

    def register_member_request(self, name, pin):
        existing_ids = [m.member_id for m in self.members]
        next_id = max(existing_ids) + 1 if existing_ids else 1001

        new_member = Member(next_id, name, pin, status="Pending")
        self.members.append(new_member)
        self.save_members()
        return True, f"Request submitted successfully!\nYour Assigned Member ID: {next_id}\nStatus: Pending Admin Approval"

    def approve_member(self, member_id):
        member = self.find_member(member_id)
        if not member:
            return False, "Member not found!"
        if member.status == "Active":
            return False, "Member is already Active."
        member.status = "Active"
        member.failed_attempts = 0
        self.save_members()
        return True, f"Member '{member.name}' approved and activated successfully!"

    def reject_member(self, member_id):
        member = self.find_member(member_id)
        if not member:
            return False, "Member not found!"
        self.members.remove(member)
        self.save_members()
        return True, f"Member '{member.name}' request rejected and removed."

    def toggle_freeze_member(self, member_id, freeze=True):
        member = self.find_member(member_id)
        if not member:
            return False, "Member not found!"
        if freeze:
            member.status = "Frozen"
            msg = f"Member '{member.name}' account frozen."
        else:
            member.status = "Active"
            member.failed_attempts = 0
            msg = f"Member '{member.name}' account unfrozen and active."
        self.save_members()
        return True, msg

    def get_member_borrowed_count(self, member_id):
        return sum(1 for b in self.books if b.borrowed_by == member_id)

    def calculate_fine(self, book):
        if book.is_available or not book.due_date:
            return 0.0, 0

        due_dt = datetime.strptime(book.due_date, DATE_FORMAT).date()
        today = datetime.now().date()

        if today > due_dt:
            overdue_days = (today - due_dt).days
            return overdue_days * FINE_PER_DAY, overdue_days

        return 0.0, 0

    def borrow_book(self, member_id, book_id):
        member = self.find_member(member_id)
        book = self.find_book(book_id)

        if not member or member.status != "Active":
            return False, "Member account is inactive, frozen, or pending approval!"

        if self.get_member_borrowed_count(member_id) >= MAX_BORROW_LIMIT:
            return False, f"Borrow limit reached! Maximum allowed: {MAX_BORROW_LIMIT} books."

        if member.unpaid_fines > 0:
            return False, f"Clear pending fines (Rs. {member.unpaid_fines:.2f}) before borrowing."

        if not book or not book.is_available:
            return False, "Book is unavailable or does not exist!"

        if book.reserved_by and book.reserved_by != member_id:
            return False, f"Book is currently reserved by another member (ID: {book.reserved_by})."

        today = datetime.now().date()
        due = today + timedelta(days=BORROW_PERIOD_DAYS)

        book.borrowed_by = member_id
        book.issue_date = today.strftime(DATE_FORMAT)
        book.due_date = due.strftime(DATE_FORMAT)
        book.borrow_count += 1
        book.reserved_by = None

        txn_id = f"TXN{len(self.transactions) + 1:04d}"
        txn = Transaction(txn_id, member_id, book_id, "Borrow")
        self.transactions.append(txn)

        self.save_books()
        self.save_transactions()
        self._generate_receipt(txn, book, member, "borrows")

        return True, f"Successfully borrowed '{book.title}'. Due Date: {book.due_date}"

    def renew_book(self, member_id, book_id):
        book = self.find_book(book_id)
        if not book or book.borrowed_by != member_id:
            return False, "You have not borrowed this book!"

        if book.is_renewed:
            return False, "This book has already been renewed once!"

        fine_amount, overdue_days = self.calculate_fine(book)
        if overdue_days > 0:
            return False, f"Cannot renew! Book is overdue by {overdue_days} days. Please return it."

        if book.reserved_by:
            return False, "Cannot renew! Another member has reserved this book."

        current_due = datetime.strptime(book.due_date, DATE_FORMAT).date()
        new_due = current_due + timedelta(days=BORROW_PERIOD_DAYS)

        book.due_date = new_due.strftime(DATE_FORMAT)
        book.is_renewed = True
        self.save_books()

        return True, f"Renewal Successful! New Due Date for '{book.title}': {book.due_date}"

    def reserve_book(self, member_id, book_id):
        member = self.find_member(member_id)
        book = self.find_book(book_id)

        if not member or member.status != "Active":
            return False, "Inactive or invalid member account!"

        if not book:
            return False, "Book not found!"

        if book.is_available:
            return False, "Book is currently available. You can borrow it directly!"

        if book.borrowed_by == member_id:
            return False, "You already have this book borrowed!"

        if book.reserved_by == member_id:
            return False, "You have already reserved this book!"

        if book.reserved_by is not None:
            return False, "Book is already reserved by another member!"

        book.reserved_by = member_id
        self.save_books()
        return True, f"Success! Reserved '{book.title}'. You will be prioritized when returned."

    def return_book(self, book_id):
        book = self.find_book(book_id)
        if not book or book.is_available:
            return False, "Book is not currently borrowed!"

        member = self.find_member(book.borrowed_by)
        fine_amount, overdue_days = self.calculate_fine(book)

        if fine_amount > 0 and member:
            member.unpaid_fines += fine_amount
            self.save_members()

        book.borrowed_by = None
        book.issue_date = None
        book.due_date = None
        book.is_renewed = False

        txn_id = f"TXN{len(self.transactions) + 1:04d}"
        member_id = member.member_id if member else 0
        txn = Transaction(txn_id, member_id, book_id, "Return", fine_amount=fine_amount)
        self.transactions.append(txn)

        self.save_books()
        self.save_transactions()
        if member:
            self._generate_receipt(txn, book, member, "returns", overdue_days, fine_amount)

        msg = f"'{book.title}' returned successfully!"
        if book.reserved_by:
            msg += f" Note: Reserved by Member ID {book.reserved_by}."
        if fine_amount > 0:
            msg += f" Overdue fine added: Rs. {fine_amount:.2f}"
        return True, msg

    def clear_fine(self, member_id):
        member = self.find_member(member_id)
        if not member:
            return False, "Member not found!"

        if member.unpaid_fines == 0:
            return False, "No pending fines to clear."

        cleared_amount = member.unpaid_fines
        member.unpaid_fines = 0.0
        self.save_members()

        txn_id = f"TXN{len(self.transactions) + 1:04d}"
        txn = Transaction(txn_id, member_id, 0, "Fine Payment", fine_amount=cleared_amount)
        self.transactions.append(txn)
        self.save_transactions()

        self._generate_fine_receipt(txn, member, cleared_amount)
        return True, f"Cleared Rs. {cleared_amount:.2f} fine for {member.name}."

    def search_books(self, query, available_only=False):
        query = query.strip().lower()
        results = []
        for b in self.books:
            if available_only and not b.is_available:
                continue
            if (
                query in b.title.lower()
                or query in b.author.lower()
                or query in b.category.lower()
            ):
                results.append(b)
        return results

    def get_defaulters_report(self):
        defaulters = []
        for m in self.members:
            borrowed_books = [b for b in self.books if b.borrowed_by == m.member_id]
            overdue_books = []
            for b in borrowed_books:
                fine, days = self.calculate_fine(b)
                if days > 0:
                    overdue_books.append((b, fine, days))

            if m.unpaid_fines > 0 or overdue_books:
                defaulters.append(
                    {
                        "member": m,
                        "unpaid_fines": m.unpaid_fines,
                        "overdue_books": overdue_books,
                    }
                )
        return defaulters

    def get_top_borrowed_books(self, limit=5):
        return sorted(self.books, key=lambda b: b.borrow_count, reverse=True)[:limit]

    def _generate_receipt(self, txn, book, member, folder, overdue_days=0, fine_amount=0.0):
        path = f"receipts/{folder}/{member.member_id}_{txn.txn_id}.txt"
        content = (
            "========================================\n"
            "        LIBRARY TRANSACTION SLIP        \n"
            "========================================\n"
            f"Txn ID     : {txn.txn_id}\n"
            f"Date       : {txn.date}\n"
            f"Member     : {member.name} ({member.member_id})\n"
            f"Book ID    : {book.book_id}\n"
            f"Title      : {book.title}\n"
            f"Txn Type   : {txn.txn_type}\n"
        )
        if txn.txn_type == "Return" and fine_amount > 0:
            content += f"Overdue    : {overdue_days} Days\n"
            content += f"Fine Added : Rs. {fine_amount:.2f}\n"
        elif txn.txn_type == "Borrow":
            content += f"Due Date   : {book.due_date}\n"

        content += "========================================\n"
        with open(path, "w") as f:
            f.write(content)

    def _generate_fine_receipt(self, txn, member, amount):
        path = f"receipts/fines/{member.member_id}_{txn.txn_id}_FINE.txt"
        content = (
            "========================================\n"
            "       FINE PAYMENT RECEIPT SLIP        \n"
            "========================================\n"
            f"Txn ID       : {txn.txn_id}\n"
            f"Date         : {txn.date}\n"
            f"Member ID    : {member.member_id}\n"
            f"Member Name  : {member.name}\n"
            f"Amount Paid  : Rs. {amount:.2f}\n"
            f"Status       : Paid in Full\n"
            "========================================\n"
        )
        with open(path, "w") as f:
            f.write(content)