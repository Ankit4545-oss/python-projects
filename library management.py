import os
filename = "libraray.txt"
#load books from file
def load_books():
    books = {}
    if os.path.exists(filename):
        with open(filename,"r") as file:
            for line in file:
                data = line.strip().split(",")
                book_id,title,author,status = data
                books[int(book_id)]={
                    "title" : title,
                    "author": author,
                    "status": status
                    }
    return books
#Save book to file
def save_books(books):
    with open(filename,"w") as file:
        for book_id, info in books.items():
            file.write(f"{book_id,{info['title']}},{info['author']},{info['status']}\n")
#Add a new book
def add_book(books):
    book_id = int(input("Enter Book-Id: "))
    title = input("Enter book title: ")
    author = input("Enter Book Author: ")
    if book_id in books:
        print("Book ID Alreday Exist ")
    else:
        books[book_id] = {"title": title,"author":author,"status":"Available"}
        print("Book Added Successfully! ")
        save_books(books)
#View all books
def view_book(books):
    if not books:
        print("No Book Found")
    else:
        print("\n-----Library Books-----")
        for book_id, info in books.items():
            print(f"ID: {book_id}|Title: {info['title']}|Author{info['author']}|Status{info['status']}")
#Issue a book
def issue_book(books):
    book_id = int(input("Enter book_id to isssue: "))
    if book_id in books:
        if books[book_id]["status"] == "Available":
            books[book_id]["status"] = "Issued"
            print("Book Issued Successfully!")
            save_books(books)
        else:
            print("Book is Already Issued!")
    else:
        print("Book_id not found!")

#Return a book
def return_book(books):
    book_id = input("Enter book_id to return: ")
    if book_id in books:
        if books[book_id]["status"] == "Issued":
            books[book_id]["status"] = "Available"
            print("Book Returned Successfully!")
            save_books(books)
        else:
            print("Book id is not issued")
    else:
        print("Book id not found!")
#search a book
def search_book(books):
    keyword = input("Enter title or author to search : ").lower()
    for book_id, info in books.items():
        if keyword in info["title"].lower() or keyword in info["author"].lower():
            print(f"ID: {book_id}|Title: {info['title']}|Author: {info['author']}|Status: {info['status']}")
            found = True
    if not found:
        print("No Matchig books found!")

#Main Menu
def main():
    books = load_books()
    while True:
        print("\n-----Library Management System-----")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Books")
        print("4. Return Books")
        print("5. Serach Books")
        print("6. Exit")

        choice = input("Enter your choice (1-6)")
        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_book(books)
        elif choice == "3":
            issue_book(books)
        elif choice == "4":
            return_book(books)
        elif choice == "5":
            search_book(books)
        elif choice == "6":
            print("Thank you for using Library Management System")
            break
        else:
            print("Invalid choice! Please Enter 1-6.")
main()

