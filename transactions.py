from datetime import datetime
import csv
import os


def generate_transaction_id():

    if not os.path.exists("transactions.csv"):
        return "T101"

    with open("transactions.csv", "r", newline="") as file:
        data = csv.reader(file)

        next(data, None)

        ids = []

        for row in data:
            if row:
                number = int(row[0][1:])
                ids.append(number)

        if not ids:
            return "T101"

        new_id = max(ids) + 1

        return "T" + str(new_id)


def issue_book():

    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")

    books = []
    members = []

    if not os.path.exists("books.csv"):
        print("No books available in the library.")
        return

    with open("books.csv", "r", newline="") as file:
        data = csv.reader(file)
        header = next(data, None)

        for row in data:
            if row:
                books.append(row)

    book_found = False

    for row in books:
        if row[0] == book_id:
            book_found = True

            if int(row[4]) <= 0:
                print("This book is currently unavailable.")
                return

            break

    if not book_found:
        print("Book not found.")
        return

    if not os.path.exists("members.csv"):
        print("No registered members found.")
        return

    with open("members.csv", "r", newline="") as file:
        data = csv.reader(file)
        next(data, None)

        for row in data:
            if row:
                members.append(row)

    member_found = False

    for row in members:
        if row[0] == member_id:
            member_found = True
            break

    if not member_found:
        print("Member not found.")
        return

    transaction_id = generate_transaction_id()
    issue_date = datetime.now().strftime("%d-%m-%Y")

    for row in books:
        if row[0] == book_id:
            row[4] = str(int(row[4]) - 1)

    with open("books.csv", "w", newline="") as file:
        data = csv.writer(file)
        data.writerow(["Book_ID", "Title", "Author", "Total_Copies", "Available_Copies"])
        data.writerows(books)

    file_exists = os.path.exists("transactions.csv")

    with open("transactions.csv", "a", newline="") as file:
        data = csv.writer(file)

        if not file_exists:
            data.writerow(["Transaction_ID", "Book_ID", "Member_ID", "Issue_Date", "Return_Date", "Status"])

        data.writerow([transaction_id, book_id, member_id, issue_date, "", "Issued"])

    print("Book issued successfully!")
    print("Transaction ID:", transaction_id)

def return_book():

    transaction_id = input("Enter Transaction ID: ")

    if not os.path.exists("transactions.csv"):
        print("No transaction records found.")
        return

    transactions = []

    with open("transactions.csv", "r", newline="") as file:
        data = csv.reader(file)
        next(data, None)

        for row in data:
            if row:
                transactions.append(row)

    transaction_found = False
    book_id = None

    for row in transactions:
        if row[0] == transaction_id:
            transaction_found = True

            if row[5] == "Returned":
                print("This book has already been returned.")
                return

            book_id = row[1]
            row[4] = datetime.now().strftime("%d-%m-%Y")
            row[5] = "Returned"

            break

    if not transaction_found:
        print("Transaction not found.")
        return

    if not os.path.exists("books.csv"):
        print("Book records not found.")
        return

    books = []

    with open("books.csv", "r", newline="") as file:
        data = csv.reader(file)
        next(data, None)

        for row in data:
            if row:
                books.append(row)

    book_found = False

    for row in books:
        if row[0] == book_id:
            row[4] = str(int(row[4]) + 1)
            book_found = True
            break

    if not book_found:
        print("Book record not found.")
        return

    with open("books.csv", "w", newline="") as file:
        data = csv.writer(file)
        data.writerow(["Book_ID", "Title", "Author", "Total_Copies", "Available_Copies"])
        data.writerows(books)

    with open("transactions.csv", "w", newline="") as file:
        data = csv.writer(file)
        data.writerow(["Transaction_ID", "Book_ID", "Member_ID", "Issue_Date", "Return_Date", "Status"])
        data.writerows(transactions)

    print("Book returned successfully!")


