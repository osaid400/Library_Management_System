# ==========================================
# LIBRARY MANAGEMENT SYSTEM
# Author: Muhammad Abdullah Farooq
# Language: Python 3.13
# =========================================== 

import sys
from src.UI import UI


class MainApp:
    @staticmethod
    def start():
        ui = UI()
        ADMIN_PIN = "0000"

        while True:
            print("\n=========================================")
            print("      LIBRARY MANAGEMENT SYSTEM          ")
            print("=========================================")
            print("1. Student / Member Login")
            print("2. Request New Member Registration")
            print("3. Librarian / Admin Portal")
            print("0. Exit")
            print("=========================================")

            choice = input("Select Option (0-3): ").strip()

            if choice == "1":
                try:
                    m_id = int(input("Enter Member ID: "))
                    pin = input("Enter PIN: ").strip()
                    member, msg = ui.manager.authenticate_member(m_id, pin)
                    if member:
                        print(f"\n{msg}")
                        ui.member_menu(member)
                    else:
                        print(f"\n{msg}")
                except ValueError:
                    print("Invalid ID format!")

            elif choice == "2":
                name = input("Enter Full Name: ").strip()
                pin = input("Set 4-digit PIN: ").strip()

                if not name or len(pin) < 4:
                    print("Invalid Name or PIN (min 4 characters)!")
                    continue

                _, msg = ui.manager.register_member_request(name, pin)
                print(f"\n{msg}")

            elif choice == "3":
                pin = input("Enter Admin Secret PIN: ").strip()
                if pin == ADMIN_PIN:
                    ui.admin_menu()
                else:
                    print("Access Denied: Invalid Admin PIN!")

            elif choice == "0":
                print("Thank you for using Library Management System!")
                sys.exit()

            else:
                print("Invalid Option!")


if __name__ == "__main__":
    MainApp.start()