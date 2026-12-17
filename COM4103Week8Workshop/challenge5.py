# Challenge 5: The Hall of a Thousand Choices

def prepareExpedition(
        travellerName,
        *equipment,
        duration=1,
        dailyFoodCost=10,
        discount=0,
        **settings):

    # Validate traveller name
    if not travellerName.strip():
        raise ValueError(
            "Traveller name cannot be empty."
        )

    # Validate expedition duration
    if duration < 0:
        raise ValueError(
            "Expedition duration cannot be negative."
        )

    # Validate daily food cost
    if dailyFoodCost < 0:
        raise ValueError(
            "Daily food cost cannot be negative."
        )

    # Validate discount percentage
    if discount < 0 or discount > 100:
        raise ValueError(
            "Discount must be between 0 and 100."
        )

    # Create expedition dictionary
    expedition = {
        "traveller": travellerName,
        "equipment": list(equipment),
        "duration": duration,
        "dailyFoodCost": dailyFoodCost,
        "discount": discount,
        "settings": settings
    }

    # Calculate original food cost
    originalCost = duration * dailyFoodCost

    # Calculate discount amount
    discountAmount = originalCost * discount / 100

    # Calculate final food cost
    totalFoodCost = originalCost - discountAmount

    # Count equipment items
    equipmentCount = len(equipment)

    # Return three separate results
    return expedition, totalFoodCost, equipmentCount


# Reusable function to display expedition details
def displayExpedition(
        travellerName,
        *equipment,
        **options):

    expedition, totalFoodCost, equipmentCount = (
        prepareExpedition(
            travellerName,
            *equipment,
            **options
        )
    )

    print("Traveller:", expedition["traveller"])

    print("Equipment:", expedition["equipment"])

    print("Duration:", expedition["duration"], "day(s)")

    print("Daily food cost:", expedition["dailyFoodCost"])

    print("Discount:", expedition["discount"], "%")

    print("\nAdditional expedition settings:")

    if expedition["settings"]:

        for key, value in expedition["settings"].items():

            print(f"{key.capitalize()}: {value}")

    else:

        print("No additional settings provided.")

    print(f"\nTotal food cost: {totalFoodCost:.2f}")

    print("Equipment count:", equipmentCount)


# Main program
def main():

    print("========================================")
    print("     THE HALL OF A THOUSAND CHOICES")
    print("========================================")

    # Test 1: Basic expedition
    print("\n===== TEST 1: BASIC EXPEDITION =====")

    displayExpedition(
        "Alex",
        "Map",
        "Torch",
        "Rope"
    )

    # Test 2: Custom expedition settings
    print("\n===== TEST 2: CUSTOM EXPEDITION =====")

    displayExpedition(
        "Mia",
        "Tent",
        "Compass",
        "Water",
        duration=5,
        dailyFoodCost=20,
        discount=10,
        destination="Enchanted Forest",
        transport="Horse",
        weather="Sunny",
        difficulty="Medium"
    )

    # Test 3: No equipment
    print("\n===== TEST 3: NO EQUIPMENT =====")

    displayExpedition(
        "John",
        duration=3,
        destination="Crystal Mine"
    )

    # Test 4: Zero-day expedition
    print("\n===== TEST 4: ZERO-DAY EXPEDITION =====")

    displayExpedition(
        "Sarah",
        "Map",
        duration=0,
        dailyFoodCost=50
    )

    # Test 5: Full discount
    print("\n===== TEST 5: FULL DISCOUNT =====")

    displayExpedition(
        "David",
        "Torch",
        duration=4,
        dailyFoodCost=25,
        discount=100
    )

    # Test 6: Invalid duration
    print("\n===== TEST 6: INVALID DURATION =====")

    try:

        prepareExpedition("Alex", duration=-2)

    except ValueError as error:

        print("Error:", error)

    # Test 7: Invalid daily food cost
    print("\n===== TEST 7: INVALID FOOD COST =====")

    try:

        prepareExpedition("Alex", dailyFoodCost=-10)

    except ValueError as error:

        print("Error:", error)

    # Test 8: Invalid discount
    print("\n===== TEST 8: INVALID DISCOUNT =====")

    try:

        prepareExpedition("Alex", discount=120)

    except ValueError as error:

        print("Error:", error)

    # Interactive expedition planner
    print("\n===== PLAN YOUR OWN EXPEDITION =====")

    try:

        travellerName = input(
            "Enter traveller name: "
        ).strip()

        equipmentInput = input(
            "Enter equipment separated by commas: "
        )

        equipment = [
            item.strip()
            for item in equipmentInput.split(",")
            if item.strip()
        ]

        durationInput = input(
            "Enter duration in days (default 1): "
        ).strip()

        duration = (
            int(durationInput)
            if durationInput else 1
        )

        foodInput = input(
            "Enter daily food cost (default 10): "
        ).strip()

        dailyFoodCost = (
            float(foodInput)
            if foodInput else 10
        )

        discountInput = input(
            "Enter discount percentage (default 0): "
        ).strip()

        discount = (
            float(discountInput)
            if discountInput else 0
        )

        # Collect additional named settings
        settings = {}

        print("\nEnter additional expedition settings.")
        print("Leave the setting name empty to finish.")

        while True:

            settingName = input(
                "Setting name: "
            ).strip()

            if settingName == "":
                break

            if settingName in (
                "travellerName",
                "duration",
                "dailyFoodCost",
                "discount"
            ):

                print("This setting name is reserved.")
                continue

            settingValue = input(
                "Setting value: "
            ).strip()

            settings[settingName] = settingValue

        # Display the final expedition report
        print("\n===== FINAL EXPEDITION REPORT =====")

        displayExpedition(
            travellerName,
            *equipment,
            duration=duration,
            dailyFoodCost=dailyFoodCost,
            discount=discount,
            **settings
        )

        print("\nChallenge completed successfully!")
        print("Reward: The Emerald Key")

    except ValueError as error:

        print("Invalid input:", error)


if __name__ == "__main__":
    main()
