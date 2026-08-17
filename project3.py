# LibrarySys - Simple library Management System

# Features:
# 1. Register users
# 2. View users
# 3. Add books
# 4. View books
# 5. Borrow books(updates quantity and history)
# 6. Return books(updates quantity andd history)
# 7. Save users and books in JSON  # JSON is used to store data permenantly as database
# 8. Simple menu for navigation

import os 
import json

USER_FILE="users.json"  # assign a file to an variable 
BOOK_FILE="books.json"

def load_json(file_name):    # load the json file to the program 
    if not os.path.exists(file_name):  # checking the json file is in folder
        return []
    try:    # if the file is there, then try block execute
        with open(file_name,'r') as f:  # we open the file in read mode
            return json.load(f)   # we loading the data and return and storing in the function
    except json.JSOnDecodeError:
        return []

def save_json(file_name,data):
    with open(file_name,"w")as f:
        json.dump(data,f,indent=4)    # entered user data goes into the respective users and books json files

def register_user(users):
    name=input("Enter your name: ")

    if any(u['name']==name for u in users):
        print('user already registered.\n')
        return users
    user={"name":name,"borrowed_books":[]}
    users.append(user)
    
    save_json(USER_FILE,users)
    print(f'user: {name} registered successfully.\n')
    return users

def view_users(users):
    if not users:
        print("No registered users.\n")
        return 
    print('-------Registered Users-------')

    for idx,user in enumerate(users,start=1):
        borrowed_titles=[b['title'] for b in user['borrowed_books']]

        print(f'{idx}. {user['name']} - Borrowed Books: {borrowed_titles}')
    print()

def add_books(books):
    title=input("Enter book title: ")
    author=input("Enter author name: ")

    try:
        quantity=int(input("Enter quantity of books:"))
    except ValueError:
        print("Invalid quantity. setting quantity = 1")
        quantity=1

    books.append({
        "title":title,
        "author":author,
        "quantity":quantity
    })
    save_json(BOOK_FILE,books)

    print(f'Book: {title} by {author} added with quantity {quantity}. \n')
    return books

def view_books(books):
    if not books:
        print("No books in the library")
        return 
    print("---- Library Books ----")
    for idx,book in enumerate(books,start=1):
         print(f'{idx}. {book['title']} by {book['author']} [Quantity:{book['quantity']}]')
    print()

def find_user(users,name):
    for user in users:
        if user['name'] == name:
            return user
    return None
        
def borrow_book(books,users):
    if  not users:
        print("No users registered.\n")
        return books,users
    user_name=input("Enter your name:")
    user=find_user(users,user_name)

    if not user:
        print("User not found.\n")
        return books,users

    view_books(books)

    if not books:
        return books,users

    try:
        choice=int(input('Enter book number:')) - 1
        if 0<=choice < len(books):
            if books[choice]['quantity'] >0:
                books[choice]['quantity'] -= 1

                user['borrowed_books'].append({
                    "title":books[choice]['title'],
                    "author":books[choice]['author']
                })

                save_json(BOOK_FILE,books)
                save_json(USER_FILE,users)

                print(f'You borrowed {books[choice]['title']} successfully')
            else:
                print("Sorry, out of stock")


        else:
            print("Invalid book number")

    except ValueError:
        print("Please enter valid number")

    return books,users

def return_book(books,users):
    user_name=input("Enter your name:")

    user=find_user(users,user_name)
    if not user:
        print("User not found")
        return books,users
    if not user['borrowed_books']:
        print("You have no books")
        return books,users

    print("\n -------Borrowed Books-------")

    for idx,borrowed_book in enumerate(user['borrowed_books'],start=1):
        print(f'{idx}. {borrowed_book['title']} by {borrowed_book['author']}')

    try:
        choice=int(input("Enter book number to return:")) - 1

        if 0<= choice <len(user['borrowed_books']):
            returning_book=user['borrowed_books'].pop(choice)

            for b in books:
                if (b['title'] == returning_book['title'] and b['author']==returning_book['author']):
                    b['quantity']+=1
                    break
            save_json(BOOK_FILE,books)
            save_json(USER_FILE,users)

            print(f"You returned {returning_book['title']} succesfully")

        else:
            print("Invalid choice\n")

    except ValueError:
        print("Please enter a valid number")
    return books,users

def main():
    users=load_json(USER_FILE)
    books=load_json(BOOK_FILE)

    while True:
        print("====== LibrarySys Menu =====")
        print("1. Register User")
        print("2. View Users")
        print("3. Add Book")
        print("4. View Books")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Exit")

        choice=input("Choose an option: ")

        if choice=='1':
            users=register_user(users)
        elif choice=='2':
            users=view_users(users)
        elif choice=='3':
            books=add_books(books)
        elif choice=='4':
            books=view_books(books)
        elif choice=='5':
            books,users=borrow_book(books,users)
        elif choice=='6':
            return_book(books,users)
        elif choice=='7':
            print("Exiting LibrarySys... Goodbye!")
            break
        else:
            print("Invalid choice, please try again.\n")
main()