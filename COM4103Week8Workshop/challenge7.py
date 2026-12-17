# Challenge 7: The Endless Crystal Mine


# Generator function to produce crystal values
def crystalSequence(
        count,
        start=1,
        step=2,
        condition=None):

    # Validate count type
    if type(count) is not int:
        raise ValueError(
            "Count must be an integer."
        )

    # Reject negative counts
    if count < 0:
        raise ValueError(
            "Count cannot be negative."
        )

    # Reject a zero step
    if step == 0:
        raise ValueError(
            "Step cannot be zero."
        )

    # Validate optional condition
    if condition is not None and not callable(condition):
        raise ValueError(
            "Condition must be a function."
        )

    # Initialise sequence variables
    current = start

    produced = 0

    # Continue until the required count is reached
    while produced < count:

        # Check whether the current value qualifies
        if condition is None or condition(current):

            # Produce one value at a time
            yield current

            produced += 1

        # Move to the next possible value
        current += step


# Function to display generated values
def displayCrystals(title, generator):

    print(f"\n===== {title} =====")

    found = False

    for crystal in generator:

        print(crystal, end=" ")

        found = True

    if not found:

        print("No crystals generated.", end="")

    print()


# Function to demonstrate lazy evaluation
def demonstrateGenerator():

    print("\n===== LAZY EVALUATION =====")

    crystals = crystalSequence(5)

    print("First crystal:", next(crystals))

    print("Second crystal:", next(crystals))

    print("Third crystal:", next(crystals))

    print("Fourth crystal:", next(crystals))

    print("Fifth crystal:", next(crystals))

    try:

        next(crystals)

    except StopIteration:

        print("Generator completed successfully.")


# Function to demonstrate invalid inputs
def testInvalidInputs():

    print("\n===== INVALID COUNT =====")

    try:

        list(crystalSequence(-3))

    except ValueError as error:

        print("Error:", error)

    print("\n===== INVALID STEP =====")

    try:

        list(crystalSequence(5, step=0))

    except ValueError as error:

        print("Error:", error)

    print("\n===== INVALID COUNT TYPE =====")

    try:

        list(crystalSequence(2.5))

    except ValueError as error:

        print("Error:", error)


# Interactive crystal generator
def interactiveGenerator():

    print("\n===== GENERATE YOUR OWN CRYSTALS =====")

    try:

        count = int(
            input("Enter number of crystals: ")
        )

        startInput = input(
            "Enter starting value (default 1): "
        ).strip()

        start = int(startInput) if startInput else 1

        stepInput = input(
            "Enter step value (default 2): "
        ).strip()

        step = int(stepInput) if stepInput else 2

        # Display filtering options
        print("\nSelect a filtering condition:")

        print("1. All values")
        print("2. Even values")
        print("3. Odd values")
        print("4. Multiples of 3")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            condition = None

        elif choice == "2":

            condition = lambda value: value % 2 == 0

        elif choice == "3":

            condition = lambda value: value % 2 != 0

        elif choice == "4":

            condition = lambda value: value % 3 == 0

        else:

            raise ValueError("Invalid filtering choice.")

        # Prevent impossible parity conditions
        if count > 0 and step % 2 == 0:

            if choice == "2" and start % 2 != 0:

                raise ValueError(
                    "This sequence cannot produce even values."
                )

            if choice == "3" and start % 2 == 0:

                raise ValueError(
                    "This sequence cannot produce odd values."
                )

        # Prevent impossible multiples of 3
        if count > 0 and choice == "4":

            if step % 3 == 0 and start % 3 != 0:

                raise ValueError(
                    "This sequence cannot produce multiples of 3."
                )

        # Create generator
        crystals = crystalSequence(
            count,
            start=start,
            step=step,
            condition=condition
        )

        print("\n===== GENERATED CRYSTALS =====")

        generatedCount = 0

        # Consume values individually
        for crystal in crystals:

            generatedCount += 1

            print(
                f"Crystal {generatedCount}: {crystal}"
            )

        print("\nTotal crystals generated:", generatedCount)

        print("Challenge completed successfully!")

        print("Reward: The Sapphire Key")

    except ValueError as error:

        print("Invalid input:", error)


# Main program
def main():

    print("========================================")
    print("        THE ENDLESS CRYSTAL MINE")
    print("========================================")

    # Test 1: Default sequence
    displayCrystals(
        "TEST 1: DEFAULT SEQUENCE",
        crystalSequence(5)
    )

    # Test 2: Custom starting value
    displayCrystals(
        "TEST 2: CUSTOM START",
        crystalSequence(5, start=10)
    )

    # Test 3: Custom positive step
    displayCrystals(
        "TEST 3: POSITIVE STEP",
        crystalSequence(5, start=2, step=3)
    )

    # Test 4: Negative step
    displayCrystals(
        "TEST 4: NEGATIVE STEP",
        crystalSequence(5, start=10, step=-2)
    )

    # Test 5: Even values
    displayCrystals(
        "TEST 5: EVEN VALUES",
        crystalSequence(
            5,
            start=1,
            step=1,
            condition=lambda value: value % 2 == 0
        )
    )

    # Test 6: Multiples of 3
    displayCrystals(
        "TEST 6: MULTIPLES OF 3",
        crystalSequence(
            5,
            start=1,
            step=1,
            condition=lambda value: value % 3 == 0
        )
    )

    # Test 7: Zero count
    displayCrystals(
        "TEST 7: ZERO COUNT",
        crystalSequence(0)
    )

    # Test 8: Negative step with filtering
    displayCrystals(
        "TEST 8: DESCENDING EVEN VALUES",
        crystalSequence(
            5,
            start=10,
            step=-1,
            condition=lambda value: value % 2 == 0
        )
    )

    # Demonstrate lazy evaluation
    demonstrateGenerator()

    # Demonstrate input validation
    testInvalidInputs()

    # Run interactive generator
    interactiveGenerator()


if __name__ == "__main__":
    main()
