 #We want to create Book inventory management system
# Functionality (Ability to add a book info + Ability to see total number of book + 
# Ability to see full data)

import sys

book_storage = {}

def count_of_book():
    print(f"Total books added so far : {len(book_storage)}")

def add_book():
    print("==== New Book Entry ====")

    title = input("Enter book title (or type exit or quit):").strip()
    
    if title.lower() in ['exit', 'quit']:
        print("Exiting the system")
        sys.exit()

    while True:
        price = input("Enter book price: ").strip()
        try :
            price = float(price)
            if price <=0 :
                raise ValueError("Price must be a positive number.")
            else :
                break
        except ValueError as e:
            print(f"User entered price {price}. EXCEPTION : {e}")
            print("Entry is not successfully. Try again.")
            continue

    book_storage[title] = price
    

def show_all_books():
    book_show_count = 1
    for title, price in book_storage.items():
        print(f"Book-No({book_show_count}). Title : {title}, Book-Price : {price}")
        book_show_count+=1


print("Welcome to the BookStore Inventory Management System.")

while True:
    print("Press 1 > Add a Book")
    print("Press 2 > Check total number of entries")
    print("Press 3 > See full book invetory data")
    print("Press 4 > Close the application")

    try : 
        option = int(input("Enter the option (1,2,3,4) : "))
    except Exception:
        print("Entered wrong value, going with byfeault option (2)")
        option = 2

    if option == 1:
        add_book()
    elif option == 2:
        count_of_book()
    elif option == 3:
        show_all_books()
        # print(f"Here is your full data : {book_storage}")
    elif option == 4:
        print("--- Closing the application ---")
        sys.exit()
    else :
        print("--- Closing the application (Entered incorrect value) ---")
        sys.exit()

    