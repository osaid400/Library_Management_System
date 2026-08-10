# src/UI.py

from src.manager import LibraryManager
from src.models import Book, Member
from src.utils import get_int_input, get_non_empty_string, get_confirm_prompt


class UI:
    def __init__(self):
        self.manager = LibraryManager()

    def admin_menu(self):
        while True:
            print("\n" + "=" * 45)
            print("          LIBRARIAN / ADMIN PANEL          ")
            print("=" * 45)
            print("1. Add New Book")
            print("2. Update Book")
            print("3. Delete Book")
            print("4. View All Books")
            print("5. View All Members")
            print("6. Pending Member Approval Requests")
            print("7. Freeze / Unfreeze Member Account")
            print("8. Clear Member Fine")
            print("9. Defaulters Report")
            print("10. Top Borrowed Books Report")
            print("11. View All Transactions")
            print("0. Back to Main Menu")
            print("=" * 45)

            choice = input("Enter choice (0-11): ").strip()

            if choice == "1":
                self._add_book()
            elif choice == "2":
                self._update_book()
            elif choice == "3":
                self._delete_book()
            elif choice == "4":
                self._view_books()
            elif choice == "5":
                self._view_members()
            elif choice == "6":
                self._manage_pending_requests()
            elif choice == "7":
                self._toggle_freeze()
            elif choice == "8":
                self._clear_fine()
            elif choice == "9":
                self._view_defaulters()
            elif choice == "10":
                self._view_top_books()
            elif choice == "11":
                self._view_transactions()
            elif choice == "0":
                break
            else:
                print("Invalid option!")

    def member_menu(self, member):
        while True:
            print("\n" + "=" * 45)
            print(f"      WELCOME, {member.name.upper()} (ID: {member.member_id})      ")
            print("=" * 45)
            print("1. View Available Books")
            print("2. Search Books")
            print("3. Borrow Book")
            print("4. Renew Borrowed Book")
            print("5. Reserve Unavailable Book")
            print("6. Return Book")
            print("7. My Account / Borrowed Books & Fine")
            print("0. Logout")
            print("=" * 45)

            choice = input("Enter choice (0-7): ").strip()

            if choice == "1":
                self._view_available_books()
            elif choice == "2":
                self._search_books()
            elif choice == "3":
                b_id = get_int_input("Enter Book ID to borrow: ")
                _, msg = self.manager.borrow_book(member.member_id, b_id)
                print(msg)
            elif choice == "4":
                b_id = get_int_input("Enter Book ID to renew: ")
                _, msg = self.manager.renew_book(member.member_id, b_id)
                print(msg)
            elif choice == "5":
                b_id = get_int_input("Enter Book ID to reserve: ")
                _, msg = self.manager.reserve_book(member.member_id, b_id)
                print(msg)
            elif choice == "6":
                b_id = get_int_input("Enter Book ID to return: ")
                _, msg = self.manager.return_book(b_id)
                print(msg)
            elif choice == "7":
                self._view_member_account(member)
            elif choice == "0":
                break
            else:
                print("Invalid option!")

    def _add_book(self):
        b_id = get_int_input("Enter Book ID: ")
        if self.manager.find_book(b_id):
            print("Book ID already exists!")
            return
        title = get_non_empty_string("Enter Title: ")
        author = get_non_empty_string("Enter Author: ")
        category = input("Enter Category: ").strip() or "General"

        new_book = Book(b_id, title, author, category)
        self.manager.books.append(new_book)
        self.manager.save_books()
        print("Book added successfully!")

    def _update_book(self):
        b_id = get_int_input("Enter Book ID to update: ")
        book = self.manager.find_book(b_id)
        if not book:
            print("Book not found!")
            return
        title = input(f"New Title ({book.title}): ").strip()
        author = input(f"New Author ({book.author}): ").strip()
        category = input(f"New Category ({book.category}): ").strip()
        if title:
            book.title = title
        if author:
            book.author = author
        if category:
            book.category = category
        self.manager.save_books()
        print("Book updated successfully!")

    def _delete_book(self):
        b_id = get_int_input("Enter Book ID to delete: ")
        book = self.manager.find_book(b_id)
        if not book:
            print("Book not found!")
            return
        if not book.is_available:
            print("Cannot delete a borrowed book!")
            return
        if get_confirm_prompt(f"Are you sure you want to delete '{book.title}'?"):
            self.manager.books.remove(book)
            self.manager.save_books()
            print("Book deleted successfully!")

    def _view_books(self):
        if not self.manager.books:
            print("No books found.")
            return
        print("\n" + "=" * 95)
        print(f"{'ID':<8} {'Title':<30} {'Author':<20} {'Category':<15} {'Status':<12} {'Reserved':<10}")
        print("=" * 95)
        for b in self.manager.books:
            status = "Available" if b.is_available else f"Borrowed ({b.borrowed_by})"
            res = f"Yes ({b.reserved_by})" if b.reserved_by else "No"
            print(f"{b.book_id:<8} {b.title:<30} {b.author:<20} {b.category:<15} {status:<12} {res:<10}")
        print("=" * 95)

    def _view_available_books(self):
        available = [b for b in self.manager.books if b.is_available]
        if not available:
            print("No available books at the moment.")
            return
        print("\n" + "=" * 80)
        print(f"{'ID':<8} {'Title':<30} {'Author':<20} {'Category':<15}")
        print("=" * 80)
        for b in available:
            print(f"{b.book_id:<8} {b.title:<30} {b.author:<20} {b.category:<15}")
        print("=" * 80)

    def _view_members(self):
        if not self.manager.members:
            print("No members found.")
            return
        print("\n" + "=" * 75)
        print(f"{'ID':<8} {'Name':<20} {'Status':<12} {'Fine (PKR)':<12} {'Failed PINs':<10}")
        print("=" * 75)
        for m in self.manager.members:
            print(f"{m.member_id:<8} {m.name:<20} {m.status:<12} Rs.{m.unpaid_fines:<10.2f} {m.failed_attempts:<10}")
        print("=" * 75)

    def _manage_pending_requests(self):
        pending = [m for m in self.manager.members if m.status == "Pending"]
        if not pending:
            print("No pending registration requests.")
            return

        print("\n" + "=" * 50)
        print(f"{'Member ID':<12} {'Applicant Name':<25} {'Status':<10}")
        print("=" * 50)
        for m in pending:
            print(f"{m.member_id:<12} {m.name:<25} {m.status:<10}")
        print("=" * 50)

        m_id = get_int_input("Enter Member ID to review (0 to cancel): ")
        if m_id == 0:
            return
        mem = self.manager.find_member(m_id)
        if not mem or mem.status != "Pending":
            print("Invalid or non-pending member ID!")
            return
        action = input("Approve (A) or Reject (R)?: ").strip().upper()
        if action == "A":
            _, msg = self.manager.approve_member(m_id)
            print(msg)
        elif action == "R":
            _, msg = self.manager.reject_member(m_id)
            print(msg)
        else:
            print("Invalid choice!")

    def _toggle_freeze(self):
        m_id = get_int_input("Enter Member ID: ")
        mem = self.manager.find_member(m_id)
        if not mem:
            print("Member not found!")
            return
        action = input(f"Current Status: {mem.status}. Freeze (F) or Unfreeze (U)?: ").strip().upper()
        if action == "F":
            _, msg = self.manager.toggle_freeze_member(m_id, freeze=True)
            print(msg)
        elif action == "U":
            _, msg = self.manager.toggle_freeze_member(m_id, freeze=False)
            print(msg)
        else:
            print("Invalid choice!")

    def _clear_fine(self):
        m_id = get_int_input("Enter Member ID: ")
        _, msg = self.manager.clear_fine(m_id)
        print(msg)

    def _view_defaulters(self):
        defaulters = self.manager.get_defaulters_report()
        if not defaulters:
            print("No defaulters found! All accounts in good standing.")
            return

        print("\n" + "=" * 80)
        print("                       DEFAULTERS REPORT                       ")
        print("=" * 80)
        for d in defaulters:
            m = d["member"]
            print(f"Member ID   : {m.member_id}")
            print(f"Name        : {m.name}")
            print(f"Unpaid Fine : Rs. {m.unpaid_fines:.2f}")
            if d["overdue_books"]:
                print("Overdue Books:")
                for b, fine, days in d["overdue_books"]:
                    print(f"  - [{b.book_id}] {b.title} ({days} days late, fine: Rs. {fine:.2f})")
            print("-" * 80)

    def _view_top_books(self):
        top_books = self.manager.get_top_borrowed_books(limit=5)
        print("\n" + "=" * 65)
        print("              TOP BORROWED BOOKS / DEMAND REPORT              ")
        print("=" * 65)
        print(f"{'ID':<8} {'Title':<30} {'Category':<15} {'Times Borrowed':<12}")
        print("=" * 65)
        for b in top_books:
            print(f"{b.book_id:<8} {b.title:<30} {b.category:<15} {b.borrow_count:<12}")
        print("=" * 65)

    def _view_transactions(self):
        if not self.manager.transactions:
            print("No transactions recorded.")
            return
        print("\n" + "=" * 75)
        print(f"{'Txn ID':<10} {'Type':<12} {'Member':<10} {'Book':<8} {'Fine':<10} {'Date':<20}")
        print("=" * 75)
        for t in self.manager.transactions:
            print(f"{t.txn_id:<10} {t.txn_type:<12} {t.member_id:<10} {t.book_id:<8} Rs.{t.fine_amount:<8.2f} {t.date:<20}")
        print("=" * 75)

    def _search_books(self):
        query = get_non_empty_string("Enter Title/Author/Category to search: ")
        avail_filter = get_confirm_prompt("Show available books only?")
        
        results = self.manager.search_books(query, available_only=avail_filter)
        if not results:
            print("No matching books found.")
            return
        print("\n" + "=" * 80)
        print(f"{'ID':<8} {'Title':<30} {'Author':<20} {'Category':<15} {'Status':<10}")
        print("=" * 80)
        for b in results:
            status = "Available" if b.is_available else "Borrowed"
            print(f"{b.book_id:<8} {b.title:<30} {b.author:<20} {b.category:<15} {status:<10}")
        print("=" * 80)

    def _view_member_account(self, member):
        mem = self.manager.find_member(member.member_id)
        borrowed = [b for b in self.manager.books if b.borrowed_by == mem.member_id]
        print("\n" + "-" * 40)
        print(f"Member ID    : {mem.member_id}")
        print(f"Name         : {mem.name}")
        print(f"Status       : {mem.status}")
        print(f"Unpaid Fines : Rs. {mem.unpaid_fines:.2f}")
        print(f"Borrowed Books ({len(borrowed)}):")
        for b in borrowed:
            _, days = self.manager.calculate_fine(b)
            due_info = f" (Due: {b.due_date})"
            if b.is_renewed:
                due_info += " [Renewed]"
            if days > 0:
                due_info += f" - OVERDUE by {days} days!"
            print(f"  - [{b.book_id}] {b.title}{due_info}")
        print("-" * 40)