# Challenge 2: The Merchant's Treasure



# Function to calculate the total treasure value
def calculateTreasure(*values, fee=0, multiplier=1):

    total = sum(values)

    # Apply the multiplier
    total = total * multiplier

    total = total - fee

    # Return the final treasure value
    return total


# Main program
def main():

    print("========================================")
    print("        THE MERCHANT'S TREASURE")
    print("========================================")

    # Test 1: Multiple treasure values
    print("\nTest 1: Multiple treasure values")
    print("Total:", calculateTreasure(10, 20, 30))

    # Test 2: Positive and negative values
    print("\nTest 2: Positive and negative values")
    print("Total:", calculateTreasure(5, -2, 8, 4))

    # Test 3: No treasure values
    print("\nTest 3: Empty treasure collection")
    print("Total:", calculateTreasure())

    # Test 4: Apply a fixed fee
    print("\nTest 4: Apply fee")
    print("Total:", calculateTreasure(
        10, 20, 30, fee=5
    ))

    # Test 5: Apply multiplier
    print("\nTest 5: Apply multiplier")
    print("Total:", calculateTreasure(
        10, 20, 30, multiplier=2
    ))

    # Test 6: Apply both fee and multiplier
    print("\nTest 6: Apply fee and multiplier")
    print("Total:", calculateTreasure(
        10, 20, fee=5, multiplier=2
    ))

    # Test 7: Fractional multiplier
    print("\nTest 7: Fractional multiplier")
    print("Total:", calculateTreasure(
        10, 20, 30, multiplier=0.5
    ))

    # Test 8: Single treasure value
    print("\nTest 8: Single treasure value")
    print("Total:", calculateTreasure(50))

    # User interaction
    print("\n===== CALCULATE YOUR TREASURE =====")

    try:

        userInput = input(
            "Enter treasure values separated by spaces: "
        )

        # Convert input into numerical values
        treasures = [
            float(value)
            for value in userInput.split()
        ]

        # Accept optional fee
        feeInput = input(
            "Enter fee (default 0): "
        ).strip()

        fee = float(feeInput) if feeInput else 0

        # Accept optional multiplier
        multiplierInput = input(
            "Enter multiplier (default 1): "
        ).strip()

        multiplier = (
            float(multiplierInput)
            if multiplierInput else 1
        )

        # Calculate final treasure value
        finalValue = calculateTreasure(
            *treasures,
            fee=fee,
            multiplier=multiplier
        )

        # Display treasure report
        print("\n===== TREASURE REPORT =====")

        print("Treasure collection:", treasures)

        print("Original total:", sum(treasures))

        print("Multiplier:", multiplier)

        print("Fixed fee:", fee)

        print(f"Final treasure value: {finalValue:.2f}")

        print("\nChallenge completed successfully!")
        print("Reward: The Silver Key")

    except ValueError:

        print("Invalid input. Please enter numerical values.")


if __name__ == "__main__":
    main()
