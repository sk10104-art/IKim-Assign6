import sqlite3

DB_NAME = "bookstore.db"

def print_divider() -> None:
    print("\n" + "-" * 40)

def pause() -> None:
    input("\nPress Enter to continue...")

def print_menu() -> None:
    print_divider()
    print("Bookstore Menu")
    print("1. View all categories")
    print("2. View all books")
    print("3. View books in a category")
    print("4. Search books by title")
    print("5. Search books by author (Extra Feature)") # Added extra feature 
    print("6. Add a new book")
    print("7. Update a book price")
    print("8. Delete a book")
    print("9. Quit")

def view_categories(cursor: sqlite3.Cursor) -> None:
    cursor.execute("SELECT categoryId, categoryName FROM category ORDER BY categoryId")
    rows = cursor.fetchall()
    print_divider()
    print("Categories")
    for row in rows: print(row)

def view_books(cursor: sqlite3.Cursor) -> None:
    cursor.execute("SELECT bookId, title, author, price FROM book ORDER BY title")
    rows = cursor.fetchall()
    print_divider()
    print("All Books")
    for row in rows: print(row)

def view_books_in_category(cursor: sqlite3.Cursor) -> None:
    category_id = input("Enter a category id: ").strip()
    cursor.execute(
        "SELECT bookId, title, author FROM book WHERE categoryId = ?", (category_id,)
    )
    rows = cursor.fetchall()
    print_divider()
    print(f"Books in Category {category_id}")
    if rows:
        for row in rows: print(row)
    else:
        print("No books found in this category.")

def search_by_title(cursor: sqlite3.Cursor) -> None:
    keyword = input("Enter a title keyword: ").strip()
    cursor.execute("SELECT bookId, title, author FROM book WHERE title LIKE ?", (f"%{keyword}%",))
    rows = cursor.fetchall()
    print_divider()
    if rows:
        for row in rows: print(row)
    else:
        print("No matches found.")

def search_by_author(cursor: sqlite3.Cursor) -> None: # New Function 
    author_name = input("Enter author name: ").strip()
    cursor.execute("SELECT bookId, title, author FROM book WHERE author LIKE ?", (f"%{author_name}%",))
    rows = cursor.fetchall()
    print_divider()
    if rows:
        for row in rows: print(row)
    else:
        print("No matches found for that author.")

def add_book(cursor: sqlite3.Cursor) -> None:
    try:
        cat_id = int(input("Category ID: "))
        title = input("Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        price = float(input("Price: "))
        img = input("Image filename: ")
        read = int(input("Read Now (0/1): "))
        cursor.execute(
            "INSERT INTO book (categoryId, title, author, isbn, price, image, readNow) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (cat_id, title, author, isbn, price, img, read)
        )
        print("Book added successfully.")
    except Exception as e:
        print(f"Error: {e}")

def update_price(cursor: sqlite3.Cursor) -> None:
    try:
        book_id = int(input("Enter book ID: "))
        new_price = float(input("Enter new price: "))
        cursor.execute("UPDATE book SET price = ? WHERE bookId = ?", (new_price, book_id))
        print("Price updated." if cursor.rowcount > 0 else "Book not found.")
    except ValueError:
        print("Invalid input.")

def delete_book(cursor: sqlite3.Cursor) -> None:
    try:
        book_id = int(input("Enter book ID to delete: "))
        cursor.execute("DELETE FROM book WHERE bookId = ?", (book_id,))
        print("Book deleted." if cursor.rowcount > 0 else "Book not found.")
    except ValueError:
        print("Invalid input.")

def main() -> None:
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()
        while True:
            print_menu()
            choice = input("\nChoose an option: ").strip()
            if choice == "1": view_categories(cursor)
            elif choice == "2": view_books(cursor)
            elif choice == "3": view_books_in_category(cursor)
            elif choice == "4": search_by_title(cursor)
            elif choice == "5": search_by_author(cursor) # Added 
            elif choice == "6": 
                add_book(cursor)
                connection.commit()
            elif choice == "7": 
                update_price(cursor)
                connection.commit()
            elif choice == "8": 
                delete_book(cursor)
                connection.commit()
            elif choice == "9": break
            else: print("Invalid choice.")
            pause()

if __name__ == "__main__":
    main()
