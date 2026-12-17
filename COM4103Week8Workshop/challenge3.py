# Challenge 3: The Royal Accountant


# Function to analyse gold coin values
def analyseGold(*coins, multiplier=1):

    # Handle an empty collection
    if len(coins) == 0:
        return 0, 0, None, None, 0

    # Apply multiplier to every coin
    adjustedCoins = [
        coin * multiplier for coin in coins
    ]

    # Calculate statistical results
    total = sum(adjustedCoins)

    count = len(adjustedCoins)

    highest = max(adjustedCoins)

    lowest = min(adjustedCoins)

    average = total / count

    # Return five separate results
    return total, count, highest, lowest, average


# Function to display analysis results
def displayResults(*coins, multiplier=1):

    # Unpack the returned values
    total, count, highest, lowest, average = (
        analyseGold(*coins, multiplier=multiplier)
    )

    print("Original coins:", coins)

    print("Multiplier:", multiplier)

    print("Total coin value:", total)

    print("Number of coins:", count)

    print("Highest coin value:", highest)

    print("Lowest coin value:", lowest)

    print(f"Average coin value: {average:.2f}")


# Main program
def main():

    print("========================================")
    print("          THE ROYAL ACCOUNTANT")
    print("========================================")

    # Test 1: Multiple coin values
    print("\nTest 1: Basic coin analysis")
    displayResults(10, 20, 30, 40, 50)

    # Test 2: Apply multiplier
    print("\nTest 2: Apply multiplier")
    displayResults(10, 20, 30, multiplier=2)

    # Test 3: Empty collection
    print("\nTest 3: Empty coin collection")
    displayResults()

    # Test 4: Positive and negative values
    print("\nTest 4: Positive and negative coins")
    displayResults(10, -5, 20, -10)

    # Test 5: Single coin
    print("\nTest 5: Single coin")
    displayResults(50)

    # Test 6: Fractional multiplier
    print("\nTest 6: Fractional multiplier")
    displayResults(10, 20, 30, multiplier=0.5)

    # User interaction
    print("\n===== ANALYSE YOUR GOLD COINS =====")

    try:

        userInput = input(
            "Enter coin values separated by spaces: "
        )

        # Convert user input into numerical values
        coins = [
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

        # Display the final analysis
        print("\n===== ROYAL ACCOUNTANT REPORT =====")

        displayResults(
            *coins,
            multiplier=multiplier
        )

        print("\nChallenge completed successfully!")
        print("Reward: The Golden Key")

    except ValueError:

        print("Invalid input. Please enter numerical values.")


if __name__ == "__main__":
    main()
