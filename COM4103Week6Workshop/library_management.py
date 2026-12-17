# WEEK 6 - LIBRARY BOOK MANAGEMENT SYSTEM

libraryBooks = [
    "Python Basics",
    "Data Science",
    "Web Development"
]

# TASK 1: CREATING AND ADDING ELEMENTS

def displayBooks(libraryBooks):
    if len(libraryBooks) == 0:
        print("No books available")
    else:
        print("\n===== AVAILABLE BOOKS =====")

        for bookIndex in range(len(libraryBooks)):
            print(f"{bookIndex}: {libraryBooks[bookIndex]}")

        print("Total books:", len(libraryBooks))


def addBook(libraryBooks, bookTitle):
    bookTitle = bookTitle.strip()

    if not bookTitle:
        print("Book title cannot be empty")
        return

    libraryBooks.append(bookTitle)
    print("Book added successfully")


def addMultipleBooks(libraryBooks, newBooks):
    validBooks = []

    for bookTitle in newBooks:
        if bookTitle.strip():
            validBooks.append(bookTitle.strip())

    if not validBooks:
        print("No valid book titles entered")
        return

    libraryBooks.extend(validBooks)
    print("Books added successfully")


def insertBook(libraryBooks, bookIndex, bookTitle):
    bookTitle = bookTitle.strip()

    if not bookTitle:
        print("Book title cannot be empty")
        return

    if 0 <= bookIndex <= len(libraryBooks):
        libraryBooks.insert(bookIndex, bookTitle)
        print("Book inserted successfully")
    else:
        print("Invalid index")

# TASK 2: SEARCHING AND COUNTING

def searchBook(libraryBooks, bookTitle):
    if bookTitle in libraryBooks:
        return libraryBooks.index(bookTitle)

    return -1


def countBooks(libraryBooks, bookTitle):
    return libraryBooks.count(bookTitle)


def linearSearchBook(libraryBooks, bookTitle):
    for bookIndex in range(len(libraryBooks)):
        if libraryBooks[bookIndex].lower() == bookTitle.lower():
            return bookIndex

    return -1


def findAllBooks(libraryBooks, bookTitle):
    matchingIndices = []

    for bookIndex in range(len(libraryBooks)):
        if libraryBooks[bookIndex].lower() == bookTitle.lower():
            matchingIndices.append(bookIndex)

    return matchingIndices


def userSearch(libraryBooks):
    bookTitle = input("Enter the book title: ").strip()

    bookIndex = linearSearchBook(libraryBooks, bookTitle)

    if bookIndex != -1:
        print("Book found at index:", bookIndex)
    else:
        print("Book not found")


# Advanced partial-title searching
def advancedSearch(libraryBooks, searchTitle):
    searchTitle = searchTitle.strip().lower()

    if not searchTitle:
        print("Search title cannot be empty")
        return

    matchingIndices = []

    for bookIndex in range(len(libraryBooks)):

        if searchTitle in libraryBooks[bookIndex].lower():
            matchingIndices.append(bookIndex)

    if matchingIndices:
        print("\n===== SEARCH RESULTS =====")

        for bookIndex in matchingIndices:
            print(f"{bookIndex}: {libraryBooks[bookIndex]}")

        print("Total matches:", len(matchingIndices))

    else:
        print("Book not found")


# TASK 3: REMOVING ELEMENTS

def removeBook(libraryBooks, bookTitle, removeAll=False):

    if bookTitle not in libraryBooks:
        print("Book not found")
        return

    if removeAll:
        removedCount = 0

        while bookTitle in libraryBooks:
            libraryBooks.remove(bookTitle)
            removedCount += 1

        print(f"{removedCount} copies removed successfully")

    else:
        libraryBooks.remove(bookTitle)
        print("Book removed successfully")


def removeBookAt(libraryBooks, bookIndex):

    if 0 <= bookIndex < len(libraryBooks):
        removedBook = libraryBooks.pop(bookIndex)
        print("Removed:", removedBook)
        return removedBook

    print("Invalid index")
    return None


def clearBooks(libraryBooks):
    libraryBooks.clear()
    print("All books removed")


# TASK 4: SORTING AND REVERSING

def sortBooks(libraryBooks, descending=False):

    libraryBooks.sort(reverse=descending)

    if descending:
        print("Books sorted in descending order")
    else:
        print("Books sorted alphabetically")


def sortBooksDescending(libraryBooks):
    sortBooks(libraryBooks, True)


def reverseBooks(libraryBooks):
    libraryBooks.reverse()
    print("Book order reversed")


# TASK 5: COPYING AND RESTORING LISTS

def backupBooks(libraryBooks):

    backupBooksList = libraryBooks.copy()

    print("Backup created successfully")

    return backupBooksList


def restoreBooks(libraryBooks, backupBooksList):

    libraryBooks.clear()
    libraryBooks.extend(backupBooksList)

    print("Library restored successfully")

    if libraryBooks == backupBooksList:
        print("Backup restoration verified successfully")


# ADVANCED CHALLENGE: DUPLICATE MANAGEMENT

def displayDuplicates(libraryBooks):

    duplicateBooks = []

    for bookTitle in libraryBooks:

        if libraryBooks.count(bookTitle) > 1:

            if bookTitle not in duplicateBooks:
                duplicateBooks.append(bookTitle)

    if not duplicateBooks:
        print("No duplicate books found")
        return

    print("\n===== DUPLICATE BOOKS =====")

    for bookTitle in duplicateBooks:

        copies = libraryBooks.count(bookTitle)

        print(f"{bookTitle}: {copies} copies")


def removeDuplicates(libraryBooks):

    uniqueBooks = []

    originalCount = len(libraryBooks)

    for bookTitle in libraryBooks:

        if bookTitle not in uniqueBooks:
            uniqueBooks.append(bookTitle)

    libraryBooks.clear()
    libraryBooks.extend(uniqueBooks)

    removedCount = originalCount - len(libraryBooks)

    print(f"{removedCount} duplicate copies removed")


# INPUT VALIDATION

def getValidIndex(message):

    try:
        return int(input(message))

    except ValueError:
        print("Invalid input. Enter a whole number")
        return None

# APPLICATION MENU

def showMenu():

    print("\n========================================")
    print("    LIBRARY BOOK MANAGEMENT SYSTEM")
    print("========================================")

    print("1.  Add a book")
    print("2.  Add multiple books")
    print("3.  Insert a book")
    print("4.  Remove a book")
    print("5.  Remove book by position")
    print("6.  Search for a book")
    print("7.  Count book occurrences")
    print("8.  Sort books alphabetically")
    print("9.  Reverse books")
    print("10. Backup book list")
    print("11. Clear book list")
    print("12. Display all books")
    print("13. Restore book list")
    print("14. Sort books in descending order")
    print("15. Linear search")
    print("16. Advanced partial-title search")
    print("17. Display duplicate books")
    print("18. Remove duplicate copies")
    print("19. Display saved backup")
    print("0.  Exit")

# MAIN APPLICATION

def main():

    backupBooksList = None

    while True:

        showMenu()

        menuChoice = input("Enter your choice: ").strip()

        # Add one book
        if menuChoice == "1":

            bookTitle = input("Enter book title: ")
            addBook(libraryBooks, bookTitle)

        # Add multiple books
        elif menuChoice == "2":

            bookTitles = input(
                "Enter book titles separated by commas: "
            )

            newBooks = bookTitles.split(",")

            addMultipleBooks(libraryBooks, newBooks)

        # Insert a book
        elif menuChoice == "3":

            displayBooks(libraryBooks)

            bookIndex = getValidIndex("Enter insertion index: ")

            if bookIndex is not None:

                bookTitle = input("Enter book title: ")

                insertBook(
                    libraryBooks,
                    bookIndex,
                    bookTitle
                )

        # Remove a book
        elif menuChoice == "4":

            bookTitle = input("Enter book title to remove: ").strip()

            if bookTitle not in libraryBooks:
                print("Book not found")

            else:

                removeChoice = input(
                    "Remove all copies? (yes/no): "
                ).strip().lower()

                if removeChoice in ["yes", "y"]:
                    removeBook(libraryBooks, bookTitle, True)

                elif removeChoice in ["no", "n"]:
                    removeBook(libraryBooks, bookTitle)

                else:
                    print("Invalid choice. Removal cancelled")

        # Remove by index
        elif menuChoice == "5":

            displayBooks(libraryBooks)

            bookIndex = getValidIndex("Enter index to remove: ")

            if bookIndex is not None:
                removeBookAt(libraryBooks, bookIndex)

        # Search using index()
        elif menuChoice == "6":

            bookTitle = input("Enter book title: ").strip()

            bookIndex = searchBook(libraryBooks, bookTitle)

            if bookIndex != -1:
                print("Book found at index:", bookIndex)
            else:
                print("Book not found")

        # Count occurrences
        elif menuChoice == "7":

            bookTitle = input("Enter book title: ").strip()

            totalCopies = countBooks(libraryBooks, bookTitle)

            print("Number of copies:", totalCopies)

        # Ascending sorting
        elif menuChoice == "8":

            sortBooks(libraryBooks)
            displayBooks(libraryBooks)

        # Reverse books
        elif menuChoice == "9":

            reverseBooks(libraryBooks)
            displayBooks(libraryBooks)

        # Create backup
        elif menuChoice == "10":

            backupBooksList = backupBooks(libraryBooks)

        # Clear library
        elif menuChoice == "11":

            confirmation = input(
                "Clear all books? (yes/no): "
            ).strip().lower()

            if confirmation in ["yes", "y"]:
                clearBooks(libraryBooks)
            else:
                print("Clear operation cancelled")

        # Display books
        elif menuChoice == "12":

            displayBooks(libraryBooks)

        # Restore backup
        elif menuChoice == "13":

            if backupBooksList is not None:

                restoreBooks(
                    libraryBooks,
                    backupBooksList
                )

                displayBooks(libraryBooks)

            else:
                print("No backup available")

        # Descending sorting
        elif menuChoice == "14":

            sortBooksDescending(libraryBooks)
            displayBooks(libraryBooks)

        # Linear search
        elif menuChoice == "15":

            userSearch(libraryBooks)

        # Advanced searching
        elif menuChoice == "16":

            searchTitle = input("Enter full or partial title: ")

            advancedSearch(libraryBooks, searchTitle)

        # Display duplicates
        elif menuChoice == "17":

            displayDuplicates(libraryBooks)

        # Remove duplicate copies
        elif menuChoice == "18":

            displayDuplicates(libraryBooks)

            confirmation = input(
                "Remove duplicate copies? (yes/no): "
            ).strip().lower()

            if confirmation in ["yes", "y"]:
                removeDuplicates(libraryBooks)
            else:
                print("Operation cancelled")

        # Display backup
        elif menuChoice == "19":

            if backupBooksList is not None:

                print("\n===== SAVED BACKUP =====")
                displayBooks(backupBooksList)

            else:
                print("No backup available")

        # Exit application
        elif menuChoice == "0":

            print("\nThank you for using the Library System.")
            print("Goodbye!")

            break

        # Invalid menu choice
        else:

            print("Invalid choice. Please try again")


# PROGRAM ENTRY POINT

if __name__ == "__main__":
    main()
