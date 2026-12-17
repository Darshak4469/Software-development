# Challenge 6: The Recursive Tower of Secrets


# PART 1: Recursive power calculation
def calculatePower(base, exponent):

    # Validate exponent type
    if type(exponent) is not int:
        raise ValueError(
            "Exponent must be an integer."
        )

    # Reject negative exponents
    if exponent < 0:
        raise ValueError(
            "Exponent cannot be negative."
        )

    # Base case
    if exponent == 0:
        return 1

    # Recursive case
    return base * calculatePower(
        base, exponent - 1
    )


# PART 2: Recursive treasure summation
def recursiveTreasureSum(values, multiplier=1):

    # Helper function for recursive calculation
    def calculateTotal(index):

        # Base case
        if index == len(values):
            return 0

        # Recursive case
        return values[index] + calculateTotal(
            index + 1
        )

    # Calculate the original total
    total = calculateTotal(0)

    # Apply multiplier once to the final total
    return total * multiplier


# Function to test recursive power calculation
def testPower():

    print("\n===== PART 1: RECURSIVE POWER =====")

    print("\nTest 1: Positive base")
    print("2 raised to 4:", calculatePower(2, 4))

    print("\nTest 2: Zero exponent")
    print("5 raised to 0:", calculatePower(5, 0))

    print("\nTest 3: Negative base, even exponent")
    print("-2 raised to 4:", calculatePower(-2, 4))

    print("\nTest 4: Negative base, odd exponent")
    print("-2 raised to 3:", calculatePower(-2, 3))

    print("\nTest 5: Zero base")
    print("0 raised to 5:", calculatePower(0, 5))

    print("\nTest 6: Decimal base")
    print("1.5 raised to 3:", calculatePower(1.5, 3))

    print("\nTest 7: Negative exponent")

    try:

        calculatePower(2, -3)

    except ValueError as error:

        print("Error:", error)

    print("\nTest 8: Non-integer exponent")

    try:

        calculatePower(2, 2.5)

    except ValueError as error:

        print("Error:", error)


# Function to test recursive treasure summation
def testTreasureSum():

    print("\n===== PART 2: RECURSIVE TREASURE SUM =====")

    # Test 1: Positive values
    treasures = [10, 20, 30, 40]

    print("\nTest 1: Positive treasure values")
    print("Treasure collection:", treasures)
    print("Total:", recursiveTreasureSum(treasures))

    # Test 2: Positive and negative values
    treasures = [10, -5, 20, -10]

    print("\nTest 2: Positive and negative values")
    print("Treasure collection:", treasures)
    print("Total:", recursiveTreasureSum(treasures))

    # Test 3: Empty collection
    print("\nTest 3: Empty treasure collection")
    print("Total:", recursiveTreasureSum([]))

    # Test 4: Single value
    print("\nTest 4: Single treasure value")
    print("Total:", recursiveTreasureSum([50]))

    # Test 5: Optional multiplier
    print("\nTest 5: Apply multiplier")
    print(
        "Total:",
        recursiveTreasureSum(
            [10, 20, 30],
            multiplier=2
        )
    )

    # Test 6: Fractional multiplier
    print("\nTest 6: Fractional multiplier")
    print(
        "Total:",
        recursiveTreasureSum(
            [10, 20, 30],
            multiplier=0.5
        )
    )

    # Test 7: Verify original collection
    treasures = [10, 20, 30]

    originalTreasures = treasures.copy()

    recursiveTreasureSum(treasures, multiplier=2)

    print("\nTest 7: Original collection verification")

    if treasures == originalTreasures:

        print("Original collection remains unchanged.")

    else:

        print("Original collection was modified.")


# Interactive power calculator
def interactivePower():

    print("\n===== CALCULATE YOUR OWN POWER =====")

    try:

        base = float(input("Enter base number: "))

        exponent = int(input("Enter exponent: "))

        result = calculatePower(base, exponent)

        print(f"Result: {result:g}")

    except ValueError as error:

        print("Invalid input:", error)

    except RecursionError:

        print("Exponent is too large for recursion.")


# Interactive treasure calculator
def interactiveTreasure():

    print("\n===== CALCULATE YOUR OWN TREASURE =====")

    try:

        userInput = input(
            "Enter treasure values separated by spaces: "
        )

        treasures = [
            float(value)
            for value in userInput.split()
        ]

        multiplierInput = input(
            "Enter multiplier (default 1): "
        ).strip()

        multiplier = (
            float(multiplierInput)
            if multiplierInput else 1
        )

        total = recursiveTreasureSum(
            treasures,
            multiplier=multiplier
        )

        print("\n===== TREASURE REPORT =====")

        print("Treasure collection:", treasures)

        print("Multiplier:", multiplier)

        print(f"Final treasure value: {total:.2f}")

    except ValueError:

        print("Invalid input. Enter numerical values.")

    except RecursionError:

        print("Treasure collection is too large.")


# Main program
def main():

    print("========================================")
    print("      THE RECURSIVE TOWER OF SECRETS")
    print("========================================")

    # Execute demonstration tests
    testPower()

    testTreasureSum()

    # Execute interactive calculators
    interactivePower()

    interactiveTreasure()

    print("\nDemonstration finished.")
    print("Run automated tests to verify the challenge.")
    print("Reward: The Ruby Key")


if __name__ == "__main__":
    main()
