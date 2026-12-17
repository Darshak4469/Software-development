# Week 8 - The Eight Keys of the Lost Kingdom



# Function to generate a personalised password
def createPassword(travellerName, secretNumber=100,
                   kingdomName="PYTHON"):

    # Validate traveller name
    if not travellerName.strip():
        raise ValueError("Traveller name cannot be empty")

    # Convert traveller name to uppercase
    travellerName = travellerName.strip().upper()

    # Generate the basic password
    password = f"{travellerName}-{secretNumber}"

    # Include the kingdom name
    if kingdomName:
        password = f"{kingdomName.upper()}-{password}"

    # Return the generated password
    return password


# Main program
def main():

    print("========================================")
    print("      THE GATEKEEPER'S PASSWORD")
    print("========================================")

    # Test 1: Name and secret number
    print("\nTest 1: Basic password")
    print(createPassword("Alex", 42, ""))

    # Test 2: Default secret number
    print("\nTest 2: Default secret number")
    print(createPassword("Mia", kingdomName=""))

    # Test 3: Custom kingdom name
    print("\nTest 3: Custom kingdom")
    print(createPassword("Alex", 42, "DRAGON"))

    # Test 4: Default kingdom name
    print("\nTest 4: Default kingdom")
    print(createPassword("Alex", 42))

    # Test 5: All default parameters
    print("\nTest 5: All default parameters")
    print(createPassword("Mia"))

    # Test 6: Lowercase traveller name
    print("\nTest 6: Lowercase traveller name")
    print(createPassword("john", 25, "castle"))

    # User interaction
    print("\n===== CREATE YOUR OWN PASSWORD =====")

    travellerName = input("Enter traveller name: ")

    secretNumber = input(
        "Enter secret number (default 100): "
    ).strip()

    kingdomName = input(
        "Enter kingdom name (default PYTHON): "
    ).strip()

    try:

        if secretNumber == "":
            secretNumber = 100
        else:
            secretNumber = int(secretNumber)

        if kingdomName == "":
            kingdomName = "PYTHON"

        password = createPassword(
            travellerName,
            secretNumber,
            kingdomName
        )

        print("\nGenerated password:", password)

        print("\nChallenge completed successfully!")
        print("Reward: The Bronze Key")

    except ValueError as error:

        print("Invalid input:", error)


if __name__ == "__main__":
    main()
