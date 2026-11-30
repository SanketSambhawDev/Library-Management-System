import csv
import os

def generate_book_id():

    if not os.path.exists("books.csv"):
        return "B101"

    with open("books.csv", "r", newline="") as file:
        data = csv.reader(file)

        next(data, None)

        ids = []

        for row in data:
            if row:
                number = int(row[0][1:])
                ids.append(number)

        if not ids:
            return "B101"

        new_id = max(ids) + 1

        return "B" + str(new_id)




def add_book():

    file_exists = os.path.exists("books.csv")

    with open("books.csv", "a", newline="") as file:
        data = csv.writer(file)

        if not file_exists:
            data.writerow(["Book_ID", "Title", "Author", "Total_Copies", "Available_Copies"])

        title = input("Enter book title: ")
        author = input("Enter author name: ")
        copies = int(input("Enter total copies: "))

        book_id = generate_book_id()

        data.writerow([book_id, title, author, copies, copies])

        print("Book added successfully!")
        print("Book ID:", book_id)

def view_books():

    if not os.path.exists("books.csv"):
        print("No books found in the library.")
        return

    with open("books.csv", "r", newline="") as file:
        data = csv.reader(file)

        header = next(data, None)

        print("\n========== LIBRARY BOOK RECORDS ==========")
        print(f"{'Book ID':<12}{'Title':<25}{'Author':<20}{'Total':<12}{'Available'}")
        print("-" * 85)

        found = False

        for row in data:
            if row:
                print(f"{row[0]:<12}{row[1]:<25}{row[2]:<20}{row[3]:<12}{row[4]}")
                found = True

        if not found:
            print("No books have been added yet.")

     


