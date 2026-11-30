
import csv
import os


def search_books():

    if not os.path.exists("books.csv"):
        print("No books found in the library.")
        return

    print("\n===== SEARCH BOOKS =====")
    print("1. Search by Book ID")
    print("2. Search by Title")
    print("3. Search by Author")

    choice = input("Enter your choice: ")

    if choice == "1":
        search_value = input("Enter Book ID: ").lower()
        column = 0

    elif choice == "2":
        search_value = input("Enter book title: ").lower()
        column = 1

    elif choice == "3":
        search_value = input("Enter author name: ").lower()
        column = 2

    else:
        print("Invalid choice.")
        return

    with open("books.csv", "r", newline="") as file:
        data = csv.reader(file)
        next(data, None)

        found = False

        print("\n========== SEARCH RESULTS ==========")
        print(f"{'Book ID':<12}{'Title':<25}{'Author':<20}{'Total':<12}{'Available'}")
        print("-" * 85)

        for row in data:
            if row and search_value in row[column].lower():
                print(f"{row[0]:<12}{row[1]:<25}{row[2]:<20}{row[3]:<12}{row[4]}")
                found = True

        if not found:
            print("No matching books found.")


