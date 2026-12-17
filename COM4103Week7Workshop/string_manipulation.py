# Week 7 - String Manipulation
# Stage 1, Stage 2 and Stage 3


# STAGE 1: BASIC STRING CHANGES

def basicStringChanges(word):

    print("\n===== BASIC STRING CHANGES =====")

    print("Original word:", word)

    print("Uppercase:", word.upper())

    print("Lowercase:", word.lower())

    print("Capitalised:", word.capitalize())

    print("Title case:", word.title())

    print("Swap case:", word.swapcase())

    print("Reversed word:", word[::-1])

    print("Number of characters:", len(word))

    print("Contains 'a':", 'a' in word)


# STAGE 2: CLEANING AND REPLACING TEXT

def cleaningAndReplacing(word):

    print("\n===== CLEANING AND REPLACING TEXT =====")

    print("Original text:", repr(word))

    print("Strip:", repr(word.strip()))

    print("Left strip:", repr(word.lstrip()))

    print("Right strip:", repr(word.rstrip()))

    cleanedWord = word.strip()

    print("Replace 'a' with '*':",
          cleanedWord.replace("a", "*"))

    # Mask all vowels
    maskedWord = cleanedWord

    for vowel in "aeiouAEIOU":
        maskedWord = maskedWord.replace(vowel, "*")

    print("Masked vowels:", maskedWord)

    # Count character occurrences
    character = input("Enter a character to count: ")

    while len(character) != 1:

        print("Please enter exactly one character.")

        character = input("Enter a character to count: ")

    print("Character occurrences:",
          cleanedWord.count(character))

    # Check prefix
    prefix = input("Enter a prefix to check: ")

    print("Starts with prefix:",
          cleanedWord.startswith(prefix))

    # Check suffix
    suffix = input("Enter a suffix to check: ")

    print("Ends with suffix:",
          cleanedWord.endswith(suffix))

    # Text alignment
    print("\n===== TEXT ALIGNMENT =====")

    print("Centre alignment:",
          cleanedWord.center(20, "-"))

    print("Left alignment:",
          cleanedWord.ljust(20, "-"))

    print("Right alignment:",
          cleanedWord.rjust(20, "-"))


# STAGE 3: REUSABLE CLEAN FUNCTION

def clean(s):

    # Remove surrounding spaces and lowercase text
    return s.strip().lower()


# STAGE 3: SPLITTING AND JOINING

def splittingAndJoining(word):

    print("\n===== SPLITTING AND JOINING =====")

    # Split a sentence into individual words
    sentence = input("Enter a sentence: ")

    words = sentence.split()

    print("Split words:", words)

    # Join words using hyphens
    joinedWords = "-".join(words)

    print("Joined with hyphens:", joinedWords)

    # Join words using spaces
    print("Joined with spaces:", " ".join(words))

    # Split comma-separated values
    csv = input("Enter comma-separated values: ")

    splitValues = csv.split(",")

    print("Split values:", splitValues)

    # Join comma-separated values using hyphens
    print("Joined values:", "-".join(splitValues))

    # Split multiline text
    poem = "Roses\nViolets\nSugar\nSpice"

    print("\nOriginal multiline text:")
    print(poem)

    lines = poem.splitlines()

    print("Split lines:", lines)

    # Join lines using semicolons
    joinedLines = ";".join(lines)

    print("Joined lines:", joinedLines)

    # Pad numbers using leading zeros
    number = input("\nEnter a number: ")

    while not number.isdigit():

        print("Invalid input. Please enter digits only.")

        number = input("Enter a number: ")

    print("Padded number:", number.zfill(5))

    # Demonstrate the reusable clean function
    print("\n===== REUSABLE CLEAN FUNCTION =====")

    print("Original text:", repr(word))

    print("Cleaned text:", repr(clean(word)))

    sample = "   HELLO PYTHON   "

    print("Sample text:", repr(sample))

    print("Cleaned sample:", repr(clean(sample)))


# MAIN PROGRAM

def main():

    print("===================================")
    print("     STRING MANIPULATION SYSTEM")
    print("===================================")

    word = input("Enter a word: ")

    # Validate empty input
    while not word.strip():

        print("Invalid input. Please enter a word.")

        word = input("Enter a word: ")

    # Stage 1
    basicStringChanges(word)

    # Stage 2
    cleaningAndReplacing(word)

    # Stage 3
    splittingAndJoining(word)


if __name__ == "__main__":
    main()
