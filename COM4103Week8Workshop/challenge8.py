# Challenge 8: The Legendary Treasure Vault

from math import isfinite


# Recursive function to count treasure digits
def countTreasureDigits(values):

    # Recursive helper function
    def countDigits(number):

        # Ignore negative signs and decimal places
        number = abs(int(number))

        # Base case
        if number < 10:
            return 1

        # Recursive case
        return 1 + countDigits(number // 10)

    # Calculate combined digit count
    return sum(
        countDigits(value)
        for value in values
    )


# Main treasure processing function
def treasureVault(
        *values,
        minimum=0,
        tax=0,
        multiplier=1,
        descending=False,
        condition=None):

    # Validate tax percentage
    if not isfinite(tax) or not 0 <= tax <= 100:

        raise ValueError(
            "Tax must be between 0 and 100."
        )

    # Validate multiplier
    if not isfinite(multiplier) or multiplier < 0:

        raise ValueError(
            "Multiplier cannot be negative or non-finite."
        )

    # Validate minimum value
    if not isfinite(minimum):

        raise ValueError(
            "Minimum must be a finite number."
        )

    # Validate custom condition
    if condition is not None and not callable(condition):

        raise ValueError(
            "Condition must be a function."
        )

    # Validate treasure values
    if not all(isfinite(value) for value in values):

        raise ValueError(
            "Treasure values must be finite numbers."
        )

    # Step 1: Filter by original minimum value
    qualifying = list(
        filter(
            lambda value: value >= minimum,
            values
        )
    )

    # Step 2: Apply optional custom condition
    if condition is not None:

        qualifying = list(
            filter(condition, qualifying)
        )

    # Step 3: Apply multiplier
    multiplied = list(
        map(
            lambda value: value * multiplier,
            qualifying
        )
    )

    # Step 4: Deduct tax percentage
    processed = list(
        map(
            lambda value: value - (value * tax / 100),
            multiplied
        )
    )

    # Step 5: Sort processed treasures
    processed = sorted(
        processed,
        reverse=descending
    )

    # Handle empty treasure collections
    if not processed:

        return [], 0, 0, 0, None, 0

    # Step 6: Calculate statistics
    total = sum(processed)

    count = len(processed)

    average = total / count

    highest = max(processed)

    # Step 7: Count digits recursively
    digitCount = countTreasureDigits(processed)

    # Return six separate results
    return (
        processed,
        total,
        count,
        average,
        highest,
        digitCount
    )


# Reusable function to display treasure reports
def displayVaultReport(title, *values, **options):

    print(f"\n===== {title} =====")

    print("Original treasures:", list(values))

    # Unpack all six returned results
    processed, total, count, average, highest, digits = (
        treasureVault(*values, **options)
    )

    print("Processed treasures:", processed)

    print(f"Total treasure value: {total:.2f}")

    print("Qualifying treasures:", count)

    print(f"Average treasure value: {average:.2f}")

    if highest is None:

        print("Highest treasure value: None")

    else:

        print(f"Highest treasure value: {highest:.2f}")

    print("Combined digit count:", digits)


# Function to demonstrate required test scenarios
def demonstrateVault():

    # Test 1: All treasures qualify
    displayVaultReport(
        "TEST 1: ALL TREASURES QUALIFY",
        10, 20, 30, 40, 50
    )

    # Test 2: Only some treasures qualify
    displayVaultReport(
        "TEST 2: SOME TREASURES QUALIFY",
        10, 50, 100, 150, 200,
        minimum=50,
        tax=10,
        multiplier=2,
        descending=True,
        condition=lambda value: value % 100 == 0
    )

    # Test 3: No treasures qualify
    displayVaultReport(
        "TEST 3: NO TREASURES QUALIFY",
        5, 10, 15, 20,
        minimum=100
    )

    # Test 4: Negative treasure values
    displayVaultReport(
        "TEST 4: NEGATIVE TREASURE VALUES",
        -100, -25, 0, 50,
        minimum=-100
    )

    # Test 5: Decimal treasure values
    displayVaultReport(
        "TEST 5: DECIMAL TREASURE VALUES",
        12.5, 25.75, 100.9
    )

    # Test 6: Full tax deduction
    displayVaultReport(
        "TEST 6: FULL TAX DEDUCTION",
        10, 20, 30,
        tax=100
    )

    # Test 7: Empty collection
    displayVaultReport(
        "TEST 7: EMPTY COLLECTION"
    )

    # Test 8: Different custom condition
    displayVaultReport(
        "TEST 8: EVEN TREASURES ONLY",
        1, 2, 3, 4, 5, 6,
        condition=lambda value: value % 2 == 0
    )


# Function to demonstrate input validation
def demonstrateValidation():

    print("\n===== INPUT VALIDATION =====")

    invalidOptions = [
        {"tax": -10},
        {"tax": 110},
        {"multiplier": -2},
        {"condition": "even"}
    ]

    for options in invalidOptions:

        try:

            treasureVault(10, 20, 30, **options)

        except ValueError as error:

            print("Error:", error)


# Interactive treasure vault
def interactiveVault():

    print("\n===== CREATE YOUR OWN TREASURE VAULT =====")

    try:

        userInput = input(
            "Enter treasure values separated by spaces: "
        )

        treasures = [
            float(value)
            for value in userInput.split()
        ]

        minimumInput = input(
            "Enter minimum value (default 0): "
        ).strip()

        minimum = (
            float(minimumInput)
            if minimumInput else 0
        )

        taxInput = input(
            "Enter tax percentage (default 0): "
        ).strip()

        tax = float(taxInput) if taxInput else 0

        multiplierInput = input(
            "Enter multiplier (default 1): "
        ).strip()

        multiplier = (
            float(multiplierInput)
            if multiplierInput else 1
        )

        print("\nSelect sorting direction:")

        print("1. Ascending")
        print("2. Descending")

        sortChoice = input("Enter choice: ").strip()

        if sortChoice not in ("", "1", "2"):

            raise ValueError("Invalid sorting choice.")

        descending = sortChoice == "2"

        print("\nSelect custom filtering condition:")

        print("1. All qualifying values")
        print("2. Even values")
        print("3. Odd integer values")
        print("4. Multiples of 10")
        print("5. Multiples of 100")

        filterChoice = input("Enter choice: ").strip()

        if filterChoice == "1":

            condition = None

        elif filterChoice == "2":

            condition = lambda value: value % 2 == 0

        elif filterChoice == "3":

            condition = lambda value: value % 2 == 1

        elif filterChoice == "4":

            condition = lambda value: value % 10 == 0

        elif filterChoice == "5":

            condition = lambda value: value % 100 == 0

        else:

            raise ValueError("Invalid filtering choice.")

        # Preserve original collection
        originalTreasures = treasures.copy()

        # Generate final report
        displayVaultReport(
            "FINAL TREASURE VAULT REPORT",
            *treasures,
            minimum=minimum,
            tax=tax,
            multiplier=multiplier,
            descending=descending,
            condition=condition
        )

        # Verify original data
        if treasures == originalTreasures:

            print("\nOriginal collection remains unchanged.")

    except (ValueError, OverflowError) as error:

        print("Invalid input:", error)


# Main program
def main():

    print("========================================")
    print("      THE LEGENDARY TREASURE VAULT")
    print("========================================")

    demonstrateVault()

    demonstrateValidation()

    interactiveVault()

    print("\n========================================")
    print("       THE EIGHT KEYS OF THE KINGDOM")
    print("========================================")

    print("1. Bronze Key")
    print("2. Silver Key")
    print("3. Golden Key")
    print("4. Crystal Key")
    print("5. Emerald Key")
    print("6. Ruby Key")
    print("7. Sapphire Key")
    print("8. Diamond Key")

    print("\nFinal challenge demonstration finished.")
    print("Run automated tests to verify the vault.")


if __name__ == "__main__":
    main()
