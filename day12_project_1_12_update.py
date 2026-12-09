'''
Take the base code of day12_project_1_12.py
Add a permanent storage to the application using "File handling"
Feel free to using  mulitple list or dictonary
'''
import json
import math
import sys
from pathlib import Path


BOOK_FILE = Path(__file__).resolve().with_name("books.json")


def load_books():
    try:
        with open(BOOK_FILE, "r", encoding="utf-8") as file:
            books = json.load(file)
    except FileNotFoundError:
        return {}
    except (OSError, ValueError) as error:
        sys.exit(f"Could not load {BOOK_FILE.name}: {error}")

    if not isinstance(books, dict):
        sys.exit(f"{BOOK_FILE.name} must contain a dictionary of books.")

    return books


def save_books(books):
    temporary_file = BOOK_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4, ensure_ascii=False)

    temporary_file.replace(BOOK_FILE)


def count_of_book():
    print(f"Total books added so far: {len(book_storage)}")


def add_book():
    print("==== New Book Entry ====")

    title = input("Enter book title (or type exit or quit): ").strip()

    if title.lower() in ("exit", "quit"):
        sys.exit("Exiting the system.")

    if not title:
        print("Please enter a book title.")
        return

    while True:
        price_text = input("Enter book price: ").strip()

        try:
            price = float(price_text)
            if not math.isfinite(price) or price <= 0:
                raise ValueError("Price must be a positive, finite number.")
        except ValueError as error:
            print(f"Invalid price '{price_text}'. {error}")
            continue

        break

    updated_books = book_storage.copy()
    updated_books[title] = price

    try:
        save_books(updated_books)
    except OSError as error:
        print(f"Could not save the book: {error}")
        return

    book_storage[title] = price
    print(f"Saved '{title}'.")


def show_all_books():
    if not book_storage:
        print("The inventory is empty.")
        return

    for number, (title, price) in enumerate(book_storage.items(), start=1):
        print(f"Book No. {number}. Title: {title}, Price: {price:.2f}")


book_storage = load_books()

print("Welcome to the Bookstore Inventory Management System.")

while True:
    print("\nPress 1 > Add a book")
    print("Press 2 > Check total number of entries")
    print("Press 3 > See full book inventory")
    print("Press 4 > Close the application")

    option = input("Enter an option (1, 2, 3, 4): ").strip()

    if option == "1":
        add_book()
    elif option == "2":
        count_of_book()
    elif option == "3":
        show_all_books()
    elif option == "4":
        print("Closing the application.")
        break
    else:
        print("Please choose 1, 2, 3, or 4.")