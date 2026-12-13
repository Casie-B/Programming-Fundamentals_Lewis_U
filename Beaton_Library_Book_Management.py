#I attempted basic level
#
#Terminal Results
#   === Full Collection ===
#   978-0547928227  The Hobbit              J.R.R. Tolkien        1937  Fantasy          Available
#   978-0062315007  The Alchemist           Paulo Coelho          1988  Fiction          Available
#   978-0062316097  Sapiens                 Yuval Noah Harari     2015  History          Available
#   978-0316769488  The Catcher in the Rye  J.D. Salinger         1951  Classic Fiction  Available
#   978-0060850524  Brave New World         Aldous Huxley         1932  Dystopian        Available
#   978-0486282114  Frankenstein            Mary Shelley          1818  Gothic Fiction   Available
#
#   'The Hobbit' checked out to Casie.
#   'The Alchemist' checked out to Marlon.
#   'The Hobbit' is already checked out.
#   'The Alchemist' has been returned and is now available.
#
#   === Sorted by Title ===
#   978-0060850524  Brave New World         Aldous Huxley         1932  Dystopian        Available
#   978-0486282114  Frankenstein            Mary Shelley          1818  Gothic Fiction   Available
#   978-0062316097  Sapiens                 Yuval Noah Harari     2015  History          Available
#   978-0062315007  The Alchemist           Paulo Coelho          1988  Fiction          Available
#   978-0316769488  The Catcher in the Rye  J.D. Salinger         1951  Classic Fiction  Available
#   978-0547928227  The Hobbit              J.R.R. Tolkien        1937  Fantasy          Checked out to Casie
#
#   === Available Books ===
#   978-0062315007  The Alchemist           Paulo Coelho          1988  Fiction          Available
#   978-0062316097  Sapiens                 Yuval Noah Harari     2015  History          Available
#   978-0316769488  The Catcher in the Rye  J.D. Salinger         1951  Classic Fiction  Available
#   978-0060850524  Brave New World         Aldous Huxley         1932  Dystopian        Available
#   978-0486282114  Frankenstein            Mary Shelley          1818  Gothic Fiction   Available
#
#Test Cases (checked on a new book, Little Women by Louisa May Alcott)
#1 Print a newly created Book:
#   978-0147514011  Little Women            Louisa May Alcott     1868  Classic Fiction  Available
#   All five fields plus the status "Available" are shown.
#2 check_out("Keisha") on an available book: returned True,
#   available became False, borrower became "Keisha".
#3 check_out("Andre") on the same (checked-out) book: returned False,
#   available stayed False, borrower stayed "Keisha".
#4 return_book(): returned "'Little Women' has been returned and is now available.",
#   available became True, borrower became None.
#5 Sorted display: titles in alphabetical order (Brave New World first).
#   Afterwards the collection list was still in its original order
#   (The Hobbit, The Alchemist, ...).
#6 Available filter: only the 5 available books appear; The Hobbit
#   (checked out to Casie) is left out.
# -----------------------------------------------------------------------


class Book:
    #Set up a new book with its details; every book starts available with no borrower
    def __init__(self, title, author, isbn, year, genre):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.genre = genre
        self.available = True
        self.borrower = None

    #Return one aligned line with the book's details and current status
    def __str__(self):
        return (f"{self.isbn:<16}{self.title:<24}{self.author:<22}"
                f"{self.year:<6}{self.genre:<17}{self.get_status()}")

    #Lend the book to a patron if it is available; return True if it worked
    def check_out(self, patron_name):
        if self.available:
            self.available = False
            self.borrower = patron_name
            return True
        return False

    #Mark the book as returned and give back a confirmation message
    def return_book(self):
        self.available = True
        self.borrower = None
        return f"'{self.title}' has been returned and is now available."

    #Return "Available" or who the book is checked out to
    def get_status(self):
        if self.available:
            return "Available"
        return f"Checked out to {self.borrower}"


#Main program

#Starter data: six books
collection = [
    Book("The Hobbit", "J.R.R. Tolkien", "978-0547928227", 1937, "Fantasy"),
    Book("The Alchemist", "Paulo Coelho", "978-0062315007", 1988, "Fiction"),
    Book("Sapiens", "Yuval Noah Harari", "978-0062316097", 2015, "History"),
    Book("The Catcher in the Rye", "J.D. Salinger", "978-0316769488", 1951, "Classic Fiction"),
    Book("Brave New World", "Aldous Huxley", "978-0060850524", 1932, "Dystopian"),
    Book("Frankenstein", "Mary Shelley", "978-0486282114", 1818, "Gothic Fiction")
]

#Step 1: show every book
print("=== Full Collection ===")
for book in collection:
    print(book)

#Step 2: check out the first two books to different patrons
print()
patrons = ["Casie", "Marlon"]
for index in range(2):
    book = collection[index]
    if book.check_out(patrons[index]):
        print(f"'{book.title}' checked out to {patrons[index]}.")
    else:
        print(f"'{book.title}' is already checked out.")

#Step 3: try to check out the first book again (it is not available now)
first_book = collection[0]
if first_book.check_out("Devon"):
    print(f"'{first_book.title}' checked out to Devon.")
else:
    print(f"'{first_book.title}' is already checked out.")

#Step 4: return the second checked-out book
print(collection[1].return_book())

#Step 5: show the books sorted by title (the original list keeps its order)
print()
print("=== Sorted by Title ===")
for book in sorted(collection, key=lambda b: b.title):
    print(book)

#Step 6: show only the books that are available
print()
print("=== Available Books ===")
available_books = [book for book in collection if book.available]
for book in available_books:
    print(book)
