# src/models.py

import hashlib
from datetime import datetime


class Book:
    def __init__(
        self,
        book_id,
        title,
        author,
        category,
        borrowed_by=None,
        issue_date=None,
        due_date=None,
        borrow_count=0,
        is_renewed=False,
        reserved_by=None,
    ):
        self.book_id = int(book_id)
        self.title = str(title).strip()
        self.author = str(author).strip()
        self.category = str(category).strip()
        self.borrowed_by = int(borrowed_by) if borrowed_by is not None else None
        self.issue_date = issue_date
        self.due_date = due_date
        self.borrow_count = int(borrow_count)
        self.is_renewed = bool(is_renewed)
        self.reserved_by = int(reserved_by) if reserved_by is not None else None

    @property
    def is_available(self):
        return self.borrowed_by is None

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "borrowed_by": self.borrowed_by,
            "issue_date": self.issue_date,
            "due_date": self.due_date,
            "borrow_count": self.borrow_count,
            "is_renewed": self.is_renewed,
            "reserved_by": self.reserved_by,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            book_id=data.get("book_id"),
            title=data.get("title"),
            author=data.get("author"),
            category=data.get("category"),
            borrowed_by=data.get("borrowed_by"),
            issue_date=data.get("issue_date"),
            due_date=data.get("due_date"),
            borrow_count=data.get("borrow_count", 0),
            is_renewed=data.get("is_renewed", False),
            reserved_by=data.get("reserved_by"),
        )


class Member:
    def __init__(
        self,
        member_id,
        name,
        pin,
        unpaid_fines=0.0,
        status="Active",
        failed_attempts=0,
        is_hashed=False,
    ):
        self.member_id = int(member_id)
        self.name = str(name).strip()
        self.__pin_hash = pin if is_hashed else self.hash_pin(pin)
        self.unpaid_fines = float(unpaid_fines)
        self.status = str(status).strip()
        self.failed_attempts = int(failed_attempts)

    @staticmethod
    def hash_pin(pin):
        return hashlib.sha256(str(pin).encode()).hexdigest()

    def verify_pin(self, pin):
        return self.__pin_hash == self.hash_pin(pin)

    def set_new_pin(self, new_pin):
        self.__pin_hash = self.hash_pin(new_pin)

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "pin_hash": self.__pin_hash,
            "unpaid_fines": self.unpaid_fines,
            "status": self.status,
            "failed_attempts": self.failed_attempts,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            member_id=data.get("member_id"),
            name=data.get("name"),
            pin=data.get("pin_hash"),
            unpaid_fines=data.get("unpaid_fines", 0.0),
            status=data.get("status", "Active"),
            failed_attempts=data.get("failed_attempts", 0),
            is_hashed=True,
        )


class Transaction:
    def __init__(
        self, txn_id, member_id, book_id, txn_type, date=None, fine_amount=0.0
    ):
        self.txn_id = str(txn_id)
        self.member_id = int(member_id)
        self.book_id = int(book_id)
        self.txn_type = str(txn_type)
        self.date = date if date else datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.fine_amount = float(fine_amount)

    def to_dict(self):
        return {
            "txn_id": self.txn_id,
            "member_id": self.member_id,
            "book_id": self.book_id,
            "txn_type": self.txn_type,
            "date": self.date,
            "fine_amount": self.fine_amount,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            txn_id=data.get("txn_id"),
            member_id=data.get("member_id"),
            book_id=data.get("book_id"),
            txn_type=data.get("txn_type"),
            date=data.get("date"),
            fine_amount=data.get("fine_amount", 0.0),
        )