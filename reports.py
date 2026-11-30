
import csv
import os


def library_reports():

    total_titles = 0
    total_copies = 0
    available_copies = 0
    issued_books = 0
    total_members = 0

    if os.path.exists("books.csv"):
        with open("books.csv", "r", newline="") as file:
            data = csv.reader(file)
            next(data, None)

            for row in data:
                if row:
                    total_titles += 1
                    total_copies += int(row[3])
                    available_copies += int(row[4])

    if os.path.exists("members.csv"):
        with open("members.csv", "r", newline="") as file:
            data = csv.reader(file)
            next(data, None)

            for row in data:
                if row:
                    total_members += 1

    if os.path.exists("transactions.csv"):
        with open("transactions.csv", "r", newline="") as file:
            data = csv.reader(file)
            next(data, None)

            for row in data:
                if row and row[5] == "Issued":
                    issued_books += 1

    print("\n========== LIBRARY REPORT ==========")
    print("Total book titles:", total_titles)
    print("Total physical copies:", total_copies)
    print("Available copies:", available_copies)
    print("Currently issued copies:", issued_books)
    print("Registered members:", total_members)
    print("====================================")

