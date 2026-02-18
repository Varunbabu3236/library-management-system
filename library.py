import csv
import os

BOOKS_FILE = "books.csv"

# Create file if not exists
if not os.path.exists(BOOKS_FILE):
    with open(BOOKS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Title", "Author", "Status"])


def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Title: ")
    author = input("Enter Author: ")

    with open(BOOKS_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([book_id, title, author, "Available"])

    print("Book Added Successfully!")


def view_books():
    with open(BOOKS_FILE, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def issue_book():
    book_id = input("Enter Book ID to issue: ")
    rows = []

    with open(BOOKS_FILE, "r") as file:
        rows = list(csv.reader(file))

    for row in rows:
        if row[0] == book_id and row[3] == "Available":
            row[3] = "Issued"

    with open(BOOKS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Book Issued!")


def return_book():
    book_id = input("Enter Book ID to return: ")
    rows = []

    with open(BOOKS_FILE, "r") as file:
        rows = list(csv.reader(file))

    for row in rows:
        if row[0] == book_id and row[3] == "Issued":
            row[3] = "Available"

    with open(BOOKS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Book Returned!")


def delete_book():
    book_id = input("Enter Book ID to delete: ")
    rows = []

    with open(BOOKS_FILE, "r") as file:
        rows = list(csv.reader(file))

    header = rows[0]
    new_rows = [header]

    for row in rows[1:]:
        if row[0] != book_id:
            new_rows.append(row)

    with open(BOOKS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(new_rows)

    print("Book Deleted!")


def menu():
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    menu()
