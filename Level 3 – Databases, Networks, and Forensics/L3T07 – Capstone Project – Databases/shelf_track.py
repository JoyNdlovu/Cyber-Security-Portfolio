import sqlite3

DB_NAME = "ebookstore.db"

# Database setup

def get_connection():
    """Return a new connection to the ebookstore database."""
    return sqlite3.connect(DB_NAME)


def initialise_database():
    """
    Create the ebookstore database with author and book tables,
    and seed them with starting data if they are empty.
    """
    with get_connection() as conn:
        cursor = conn.cursor()

        # Author table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS author (
                id      INTEGER PRIMARY KEY,
                name    TEXT    NOT NULL,
                country TEXT    NOT NULL
            )
        """)

        # Book table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS book (
                id       INTEGER PRIMARY KEY,
                title    TEXT    NOT NULL,
                authorID INTEGER NOT NULL,
                qty      INTEGER NOT NULL,
                FOREIGN KEY (authorID) REFERENCES author (id)
            )
        """)

        # Seed author data (only if the table is empty)
        cursor.execute("SELECT COUNT(*) FROM author")
        if cursor.fetchone()[0] == 0:
            authors = [
                (1290, "Charles Dickens", "England"),
                (8937, "J.K. Rowling",    "England"),
                (2356, "C.S. Lewis",      "Ireland"),
                (6380, "J.R.R. Tolkien",  "South Africa"),
                (5620, "Lewis Carroll",   "England"),
            ]
            cursor.executemany(
                "INSERT INTO author (id, name, country) VALUES (?, ?, ?)",
                authors
            )

        # Seed book data (only if the table is empty)
        cursor.execute("SELECT COUNT(*) FROM book")
        if cursor.fetchone()[0] == 0:
            books = [
                (3001, "A Tale of Two Cities",                     1290, 30),
                (3002, "Harry Potter and the Philosopher's Stone",  8937, 40),
                (3003, "The Lion, the Witch and the Wardrobe",     2356, 25),
                (3004, "The Lord of the Rings",                    6380, 37),
                (3005, "Alice's Adventures in Wonderland",         5620, 12),
            ]
            cursor.executemany(
                "INSERT INTO book (id, title, authorID, qty) VALUES (?, ?, ?, ?)",
                books
            )

        conn.commit()

# Input validation helpers

def validate_four_digit_id(prompt):
    """
    Repeatedly prompt the user until they enter a valid 4-digit
    positive integer, then return it as an int.
    """
    while True:
        raw = input(prompt).strip()
        if raw.isdigit() and len(raw) == 4:
            return int(raw)
        print("ID must be exactly 4 digits (e.g. 3001). Please try again.")


def validate_positive_integer(prompt):
    """
    Repeatedly prompt the user until they enter a non-negative
    integer (0 or greater), then return it as an int.
    """
    while True:
        raw = input(prompt).strip()
        if raw.isdigit():
            return int(raw)
        print("Please enter a whole number (0 or greater).")


def validate_non_empty_string(prompt):
    """
    Repeatedly prompt the user until they enter a non-empty string,
    then return the stripped string.
    """
    while True:
        raw = input(prompt).strip()
        if raw:
            return raw
        print("This field cannot be empty. Please try again.")


def validate_menu_choice(prompt, valid_choices):
    """
    Repeatedly prompt the user until they enter one of the
    recognised options in valid_choices, then return their choice.

    Args:
        prompt (str): The message shown to the user.
        valid_choices (set): A set of accepted string values.

    Returns:
        str: The validated choice entered by the user.
    """
    while True:
        choice = input(prompt).strip()
        if choice in valid_choices:
            return choice
        options = ", ".join(sorted(valid_choices))
        print(f"Invalid option. Please enter one of: {options}")

# Menu action functions

def enter_book():
    """Prompt the clerk to add a new book (and author if needed) to the database."""
    print("\n── Enter New Book ──────────────────────────────")
    book_id   = validate_four_digit_id("  Book ID (4 digits)  : ")
    title     = validate_non_empty_string("  Title               : ")
    author_id = validate_four_digit_id("  Author ID (4 digits): ")
    qty       = validate_positive_integer("  Quantity            : ")

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            # If the author does not exist yet, collect their details first.
            cursor.execute("SELECT id FROM author WHERE id = ?", (author_id,))
            if cursor.fetchone() is None:
                print(f"\n Author ID {author_id} not found. Please add the author's details.")
                author_name    = validate_non_empty_string("  Author Name   : ")
                author_country = validate_non_empty_string("  Author Country: ")
                cursor.execute(
                    "INSERT INTO author (id, name, country) VALUES (?, ?, ?)",
                    (author_id, author_name, author_country)
                )

            cursor.execute(
                "INSERT INTO book (id, title, authorID, qty) VALUES (?, ?, ?, ?)",
                (book_id, title, author_id, qty)
            )
            conn.commit()
            print(f"\n  ✔  Book '{title}' added successfully.")

    except sqlite3.IntegrityError:
        print(f"\n  ✖  A book with ID {book_id} already exists.")
    except sqlite3.Error as e:
        print(f"\n  ✖  Database error: {e}")


def update_book():
    """
    Prompt the clerk to update a book record.

    The clerk first enters the book ID, reviews the current record,
    then chooses which field to change.  The update sub-menu uses a
    strict validation loop so that unrecognised input is rejected and
    the user is re-prompted instead of silently defaulting to any action.

    Options:
        1 – Quantity  (updates the book table)
        2 – Title     (updates the book table)
        3 – Author Name    (updates the author table)
        4 – Author Country (updates the author table)
        5 – Author ID (validates the new ID exists, then updates the book table)
        0 – Cancel
    """
    print("\n── Update Book ─────────────────────────────────")
    book_id = validate_four_digit_id("  Enter Book ID to update: ")

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            # Fetch the current record via INNER JOIN so we can show full details.
            cursor.execute("""
                SELECT book.id, book.title, book.qty,
                       author.id, author.name, author.country
                FROM book
                INNER JOIN author ON book.authorID = author.id
                WHERE book.id = ?
            """, (book_id,))
            row = cursor.fetchone()

            if row is None:
                print(f"\n  ✖  No book found with ID {book_id}.")
                return

            b_id, b_title, b_qty, a_id, a_name, a_country = row

            print(f"\n  Current record:")
            print(f"    Title          : {b_title}")
            print(f"    Quantity       : {b_qty}")
            print(f"    Author ID      : {a_id}")
            print(f"    Author Name    : {a_name}")
            print(f"    Author Country : {a_country}")

            print("\n  What would you like to update?")
            print("    1. Quantity")
            print("    2. Title")
            print("    3. Author Name")
            print("    4. Author Country")
            print("    5. Author ID  (link book to a different existing author)")
            print("    0. Cancel")

            # Strict validation loop — only recognised options are accepted.
            # Any other input is rejected and the user is prompted again.
            choice = validate_menu_choice(
                "\n  Enter choice: ",
                valid_choices={"0", "1", "2", "3", "4", "5"}
            )

            if choice == "0":
                print(" Update cancelled.")
                return

            elif choice == "1":
                new_qty = validate_positive_integer("  New Quantity: ")
                cursor.execute(
                    "UPDATE book SET qty = ? WHERE id = ?",
                    (new_qty, book_id)
                )
                print(f"\n Quantity updated to {new_qty}.")

            elif choice == "2":
                new_title = validate_non_empty_string("  New Title: ")
                cursor.execute(
                    "UPDATE book SET title = ? WHERE id = ?",
                    (new_title, book_id)
                )
                print(f"\n Title updated to '{new_title}'.")

            elif choice == "3":
                new_name = validate_non_empty_string("  New Author Name: ")
                cursor.execute(
                    "UPDATE author SET name = ? WHERE id = ?",
                    (new_name, a_id)
                )
                print(f"\n Author name updated to '{new_name}'.")

            elif choice == "4":
                new_country = validate_non_empty_string("  New Author Country: ")
                cursor.execute(
                    "UPDATE author SET country = ? WHERE id = ?",
                    (new_country, a_id)
                )
                print(f"\n Author country updated to '{new_country}'.")

            elif choice == "5":
                # Author ID change: validate the new ID exists before updating.
                new_author_id = validate_four_digit_id("  New Author ID (4 digits): ")
                cursor.execute(
                    "SELECT id, name FROM author WHERE id = ?",
                    (new_author_id,)
                )
                author_row = cursor.fetchone()
                if author_row is None:
                    print(f"\n Author ID {new_author_id} does not exist in the database.")
                    print("     Add the author first via the 'Enter book' option.")
                    return
                cursor.execute(
                    "UPDATE book SET authorID = ? WHERE id = ?",
                    (new_author_id, book_id)
                )
                print(f"\n Author ID updated to {new_author_id} ({author_row[1]}).")

            conn.commit()

    except sqlite3.Error as e:
        print(f"\n Database error: {e}")


def delete_book():
    """Prompt the clerk to delete a book from the database after confirmation."""
    print("\n── Delete Book ─────────────────────────────────")
    book_id = validate_four_digit_id("  Enter Book ID to delete: ")

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT title FROM book WHERE id = ?", (book_id,))
            row = cursor.fetchone()

            if row is None:
                print(f"\n No book found with ID {book_id}.")
                return

            title = row[0]
            confirm = input(
                f"\n  Are you sure you want to delete '{title}'? (yes/no): "
            ).strip().lower()

            if confirm == "yes":
                cursor.execute("DELETE FROM book WHERE id = ?", (book_id,))
                conn.commit()
                print(f"\n Book '{title}' deleted.")
            else:
                print("  Deletion cancelled.")

    except sqlite3.Error as e:
        print(f"\n Database error: {e}")


def search_books():
    """
    Search the database by title keyword or by exact book ID.
    Results are displayed in a formatted table including author name.
    """
    print("\n── Search Books ────────────────────────────────")
    print("  Search by:")
    print("    1. Title keyword")
    print("    2. Book ID")

    # Strict validation loop for the search sub-menu as well.
    choice = validate_menu_choice(
        "\n  Enter choice: ",
        valid_choices={"1", "2"}
    )

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            if choice == "2":
                book_id = validate_four_digit_id("  Book ID: ")
                cursor.execute("""
                    SELECT book.id, book.title, author.name, book.qty
                    FROM book
                    INNER JOIN author ON book.authorID = author.id
                    WHERE book.id = ?
                """, (book_id,))
            else:
                keyword = validate_non_empty_string("  Title keyword: ")
                cursor.execute("""
                    SELECT book.id, book.title, author.name, book.qty
                    FROM book
                    INNER JOIN author ON book.authorID = author.id
                    WHERE book.title LIKE ?
                """, (f"%{keyword}%",))

            results = cursor.fetchall()

            if not results:
                print("\n  No matching books found.")
                return

            print(f"\n  {'ID':<6} {'Title':<45} {'Author':<20} {'Qty'}")
            print("  " + "-" * 78)
            for b_id, b_title, a_name, qty in results:
                print(f"  {b_id:<6} {b_title:<45} {a_name:<20} {qty}")

    except sqlite3.Error as e:
        print(f"\n Database error: {e}")


def view_all_book_details():
    """
    Display title, author name, and country for every book in the database.
    Uses the zip() function to iterate over the three data columns together,
    as specified in the task requirements.
    """
    print("\n── Details of All Books ────────────────────────")

    try:
        with get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT book.title, author.name, author.country
                FROM book
                INNER JOIN author ON book.authorID = author.id
            """)
            rows = cursor.fetchall()

        if not rows:
            print("  No books in the database.")
            return

        # Unpack columns then zip() them together as required by the task.
        titles    = [r[0] for r in rows]
        names     = [r[1] for r in rows]
        countries = [r[2] for r in rows]

        print("\nDetails")
        print("-" * 50)
        for title, name, country in zip(titles, names, countries):
            print(f"Title: {title}")
            print(f"Author's Name: {name}")
            print(f"Author's Country: {country}")
            print("-" * 50)

    except sqlite3.Error as e:
        print(f"\n  ✖  Database error: {e}")

# Main menu

def display_menu():
    """Print the main navigation menu."""
    print("\n╔══════════════════════════════╗")
    print("║       SHELF TRACK MENU       ║")
    print("╠══════════════════════════════╣")
    print("║  1. Enter book               ║")
    print("║  2. Update book              ║")
    print("║  3. Delete book              ║")
    print("║  4. Search books             ║")
    print("║  5. View details of all books║")
    print("║  0. Exit                     ║")
    print("╚══════════════════════════════╝")

def main():
    """Initialise the database and run the main menu loop."""
    initialise_database()
    print("\nWelcome to Shelf Track – Bookstore Inventory System")

    menu_actions = {
        "1": enter_book,
        "2": update_book,
        "3": delete_book,
        "4": search_books,
        "5": view_all_book_details,
    }

    while True:
        display_menu()
        choice = input("\nEnter option: ").strip()

        if choice == "0":
            print("\nGoodbye! Database connection closed.\n")
            break
        elif choice in menu_actions:
            menu_actions[choice]()
        else:
            print("\nInvalid option. Please enter a number from the menu.")

if __name__ == "__main__":
    main()
