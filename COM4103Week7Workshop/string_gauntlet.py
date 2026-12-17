# Week 7 - String Manipulation
# Stage 4: String Gauntlet Game

import random


WORDS = [
    "python",
    "castle",
    "window",
    "forest",
    "bridge",
    "guitar",
    "dinosaur",
    "umbrella"
]

# Keep correct answers hidden
REVEAL_ANSWERS = False


# UTILITIES

def clean(s):
    return s.strip().lower()


def redact(answer):
    return "<hidden>" if not REVEAL_ANSWERS else answer


# COMPLETED STRING MANIPULATION FUNCTIONS

# Function 1: Reverse using slicing
def StringManipulationReverse(word):

    clue = word[::-1]

    return clue[::-1]


# Function 2: Uppercase and lowercase
def StringManipulationUpperLowerLowered(word):

    clue = word.upper()

    return word.lower()


# Function 3: Title case
def StringManipulationTitleCase(word):

    sentence = f"{word} is great"

    return sentence.title()


# Function 4: Swap case
def StringManipulationSwapcase(text):

    return text.swapcase()


# Function 5: Strip surrounding spaces
def StringManipulationStrip(sample):

    return sample.strip()


# Function 6: Remove leading hyphens
def StringManipulationLstrip(sample):

    return sample.lstrip("-")


# Function 7: Centre alignment
def StringManipulationCentre(text):

    return text.center(20, "-")


# Function 8: Prefix and suffix checking
def StringManipulationStartsEnds(word, pre, suf):

    starts = "yes" if word.startswith(pre) else "no"

    ends = "yes" if word.endswith(suf) else "no"

    return starts, ends


# Function 9: Find and index
def StringManipulationFindIndex(s, sub):

    pos_find = s.find(sub)

    pos_index = s.index(sub)

    return pos_find, pos_index


# Function 10: Count character occurrences
def StringManipulationCount(word, ch):

    return word.count(ch)


# Function 11: Split and join CSV
def StringManipulationSplitJoin(csv):

    return "-".join(csv.split(","))


# Function 12: Split and join multiline text
def StringManipulationSplitlinesJoin(poem):

    return ";".join(poem.splitlines())


# Function 13: Pad numbers with zeros
def StringManipulationZfill(n):

    return n.zfill(5)


# Function 14: Character classification
def StringManipulationCharTests(s):

    return (
        s.isalpha(),
        s.isdigit(),
        s.isalnum(),
        s.isspace(),
        s.islower(),
        s.isupper(),
        s.istitle()
    )

# WRAPPER PUZZLES

# Puzzle 1: Reverse word
def pReverse(word):

    target = StringManipulationReverse(word)

    clue = word[::-1]

    guess = input(
        f"Reverse it (must use slicing). Clue: {clue}"
        "\nOriginal: "
    )

    ok = clean(guess) == clean(target)

    return ok, redact(target)


# Puzzle 2: Uppercase to lowercase
def pUpperLower(word):

    target = StringManipulationUpperLowerLowered(word)

    clue = word.upper()

    guess = input(
        f"Make this lowercase (must use .lower()): {clue}"
        "\nLowercase: "
    )

    ok = clean(guess) == target

    return ok, redact(target)


# Puzzle 3: Title case
def pTitle(word):

    target = StringManipulationTitleCase(word)

    sentence = f"{word} is great"

    clue = sentence.lower()

    guess = input(
        f"Title-case this (must use .title()): '{clue}'"
        "\nAnswer: "
    )

    ok = guess == target

    return ok, redact(target)


# Puzzle 4: Swap case
def pSwapcase(_word):

    clue_text = "PyThOn RuLeS"

    target = StringManipulationSwapcase(clue_text)

    guess = input(
        f"Swap the case (must use .swapcase()): {clue_text}"
        "\nAnswer: "
    )

    ok = guess == target

    return ok, redact(target)


# Puzzle 5: Strip spaces
def pStrip(_word):

    sample = " spaced out "

    target = StringManipulationStrip(sample)

    guess = input(
        f"Trim spaces (must use .strip()): [{sample}]"
        "\nAnswer: "
    )

    ok = guess == target

    return ok, redact(target)


# Puzzle 6: Remove leading hyphens
def pLstripRstrip(_word):

    sample = "---left only"

    target = StringManipulationLstrip(sample)

    guess = input(
        f"Remove leading '-' only: [{sample}]"
        "\nAnswer: "
    )

    ok = guess == target

    return ok, redact(target)


# Puzzle 7: Replace vowels
def pReplace(word):

    masked = word

    for vowel in "aeiouAEIOU":
        masked = masked.replace(vowel, "*")

    clue = masked

    guess = input(
        f"Unmask vowels in '{clue}' "
        "(type original word)."
        "\nAnswer: "
    )

    ok = clean(guess) == clean(word)

    return ok, redact(word)


# Puzzle 8: Centre alignment
def pAlign(_word):

    text = "MENU"

    target = StringManipulationCentre(text)

    guess = input(
        "Centre 'MENU' to width 20 with '-' "
        "(must use .center()):"
        "\nAnswer: "
    )

    ok = guess == target

    return ok, redact(target)


# Puzzle 9: Prefix and suffix
def pPrefixSuffix(word):

    pre = word[:2]

    suf = word[-2:]

    correct_pre, correct_suf = (
        StringManipulationStartsEnds(word, pre, suf)
    )

    guess_pre = input(
        f"Does '{word}' start with '{pre}'? (yes/no): "
    ).strip().lower()

    guess_suf = input(
        f"Does '{word}' end with '{suf}'? (yes/no): "
    ).strip().lower()

    ok = (
        guess_pre == correct_pre
        and guess_suf == correct_suf
    )

    return ok, redact(
        f"starts:{correct_pre}, ends:{correct_suf}"
    )


# Puzzle 10: Find and index
def pFindIndex(_word):

    s = "mississippi"

    pos_find, pos_index = (
        StringManipulationFindIndex(s, "ss")
    )

    ans1 = input(
        f"In '{s}', find position of 'ss' "
        "(must use .find()): "
    )

    ans2 = input(
        "...and (must use .index()): "
    )

    try:

        ok = (
            int(ans1) == pos_find
            and int(ans2) == pos_index
        )

    except ValueError:

        ok = False

    return ok, redact(
        f"find:{pos_find}, index:{pos_index}"
    )


# Puzzle 11: Count characters
def pCount(word):

    ch = random.choice("aeiou")

    target = StringManipulationCount(word, ch)

    ans = input(
        f"How many '{ch}' in '{word}'? "
        f"(must use .count('{ch}')): "
    )

    try:

        ok = int(ans) == target

    except ValueError:

        ok = False

    return ok, redact(str(target))


# Puzzle 12: Split and join
def pSplitJoin(_word):

    csv = "red,blue,green"

    target = StringManipulationSplitJoin(csv)

    ans = input(
        f"Turn commas into hyphens: {csv}"
        "\nAnswer: "
    )

    ok = ans == target

    return ok, redact(target)


# Puzzle 13: Split and join lines
def pSplitlinesJoin(_word):

    poem = "Roses\nViolets\nSugar\nSpice"

    target = StringManipulationSplitlinesJoin(poem)

    print("Original text:")
    print(poem)

    ans = input(
        "Join lines with ';' (no spaces) "
        "(must use .splitlines() and .join()): "
    )

    ok = ans == target

    return ok, redact(target)


# Puzzle 14: Zero padding
def pZfill(_word):

    n = "42"

    target = StringManipulationZfill(n)

    ans = input(
        "Pad '42' to width 5 with zeros "
        "(must use .zfill(5)):"
        "\nAnswer: "
    )

    ok = ans == target

    return ok, redact(target)


# Puzzle 15: Character classification
def pCharTests(_word):

    s = input(
        "Type something; we'll classify it.\n"
        "Try: .isalpha(), .isdigit(), .isalnum(), "
        ".isspace(), .islower(), .isupper(), "
        ".istitle()\n"
        "Input: "
    )

    results = StringManipulationCharTests(s)

    print(
        "alpha digit alnum space lower upper title ->",
        results
    )

    ok = any(results)

    return ok, "At least one of the tests should be True."

# LIST OF ALL PUZZLES

PUZZLES = [
    pReverse,
    pUpperLower,
    pTitle,
    pSwapcase,
    pStrip,
    pLstripRstrip,
    pReplace,
    pAlign,
    pPrefixSuffix,
    pFindIndex,
    pCount,
    pSplitJoin,
    pSplitlinesJoin,
    pZfill,
    pCharTests
]

# MAIN GAME

def main():

    print("========================================")
    print("          STRING GAUNTLET GAME")
    print("========================================")

    print("Complete the string manipulation puzzles.")
    print("You have 3 lives and a maximum of 5 rounds.")
    print("Each correct answer earns 1 point.")
    print("Correct answers remain hidden on failure.")

    lives = 3

    score = 0

    rounds = 5

    for r in range(1, rounds + 1):

        # Randomly select a word
        word = random.choice(WORDS)

        # Randomly select a puzzle
        puzzle = random.choice(PUZZLES)

        print(
            f"\n=== Round {r} | "
            f"Lives: {lives} | "
            f"Score: {score} ==="
        )

        correct, reveal = puzzle(word)

        if correct:

            print("Correct!")

            score += 1

        else:

            print(f"Not quite. Answer: {reveal}")

            lives -= 1

        if lives == 0:

            print("You have lost all your lives.")

            break

    print("\n========================================")
    print("              GAME OVER")
    print("========================================")

    print(f"Final score: {score}")
    print(f"Lives remaining: {lives}")

    print("Thank you for playing!")


# PROGRAM ENTRY POINT

if __name__ == "__main__":
    main()
