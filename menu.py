
from books import add_book, view_books
from members import register_member, view_members
from transactions import issue_book, return_book
from search import search_books
from reports import library_reports


def book_menu():

    while True:
        print("\n===== BOOK MANAGEMENT =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


def member_menu():

    while True:
        print("\n===== MEMBER MANAGEMENT =====")
        print("1. Register Member")
        print("2. View Members")
        print("3. Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_member()
        elif choice == "2":
            view_members()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")


def main_menu():

    while True:
        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Book Management")
        print("2. Member Management")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. Library Reports")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_menu()

        elif choice == "2":
            member_menu()

        elif choice == "3":
            issue_book()

        elif choice == "4":
            return_book()

        elif choice == "5":
            search_books()

        elif choice == "6":
            library_reports()

        elif choice == "7":
            print("Thank you for using the Library Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


main_menu()
