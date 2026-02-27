from .core import Book, Library


def main():
    library = Library()

    book1 = Book("It End with Us", "Colleen Hoover", 384)
    book2 = Book("Slam", "Walter Dean Myers", 240)

    # Admin adding books to the library
    library.add_book(book1, user_role="Admin")
    library.add_book(book2, user_role="Admin")

    print("Books in the library:")
    for book in library:
        print(f"- {book} ({len(book)} pages)")

    # Borrowing a book
    print("\nBorrowing  a Book ...")
    borrowed = library.borrow_book("It End with Us")
    print("Borrowed:", borrowed)

    # Returning a book
    print("\nReturning a Book ...")
    returned = library.return_book("It End with Us")
    print("Returned:", returned)


if __name__ == "__main__":
    main()
