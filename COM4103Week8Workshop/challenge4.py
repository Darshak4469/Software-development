# Challenge 4: The Enchanted Sorting Stone

treasures = [
    ("Ruby", 120, 3),
    ("Emerald", 80, 5),
    ("Diamond", 300, 1),
    ("Sapphire", 150, 2),
    ("Pearl", 60, 8)
]


# Operation 1: Sort alphabetically by name
def sortByName(records):

    return sorted(
        records,
        key=lambda treasure: treasure[0]
    )


# Operation 2: Sort by individual value
def sortByValue(records):

    return sorted(
        records,
        key=lambda treasure: treasure[1],
        reverse=True
    )


# Operation 3: Filter treasures above 100
def filterTreasures(records, minimum=100):

    return list(
        filter(
            lambda treasure: treasure[1] > minimum,
            records
        )
    )


# Operation 4: Calculate total treasure values
def calculateTotalValues(records):

    return list(
        map(
            lambda treasure: (
                treasure[0],
                treasure[1] * treasure[2]
            ),
            records
        )
    )


# Operation 5: Sort by total treasure value
def sortByTotalValue(records):

    return sorted(
        records,
        key=lambda treasure: (
            -(treasure[1] * treasure[2]),
            treasure[0]
        )
    )


# Reusable function to display treasure records
def displayTreasures(title, records):

    print(f"\n===== {title} =====")

    print(f"{'Name':<12}{'Value':>10}"
          f"{'Quantity':>12}{'Total':>10}")

    print("-" * 44)

    for name, value, quantity in records:

        total = value * quantity

        print(
            f"{name:<12}{value:>10}"
            f"{quantity:>12}{total:>10}"
        )

    if not records:

        print("No treasures found.")


# Main program
def main():

    print("========================================")
    print("      THE ENCHANTED SORTING STONE")
    print("========================================")

    # Preserve a copy for verification
    originalTreasures = treasures.copy()

    # Display original collection
    displayTreasures(
        "ORIGINAL TREASURE COLLECTION",
        treasures
    )

    # Operation 1
    alphabetical = sortByName(treasures)

    displayTreasures(
        "SORTED ALPHABETICALLY",
        alphabetical
    )

    # Operation 2
    byValue = sortByValue(treasures)

    displayTreasures(
        "SORTED BY INDIVIDUAL VALUE",
        byValue
    )

    # Operation 3
    filtered = filterTreasures(treasures)

    displayTreasures(
        "TREASURES WITH VALUE ABOVE 100",
        filtered
    )

    # Operation 4
    totalValues = calculateTotalValues(treasures)

    print("\n===== TOTAL TREASURE VALUES =====")

    print(f"{'Name':<15}{'Total Value':>15}")

    print("-" * 30)

    for name, total in totalValues:

        print(f"{name:<15}{total:>15}")

    # Operation 5
    byTotal = sortByTotalValue(treasures)

    displayTreasures(
        "SORTED BY TOTAL VALUE",
        byTotal
    )

    # Verify that the original list is unchanged
    print("\n===== ORIGINAL DATA VERIFICATION =====")

    if treasures == originalTreasures:

        print("Original collection remains unchanged.")

    else:

        print("Warning: Original collection was modified.")

    # Automated testing
    print("\n===== AUTOMATED TESTING =====")

    assert sortByName(treasures)[0][0] == "Diamond"

    assert sortByValue(treasures)[0][0] == "Diamond"

    assert len(filterTreasures(treasures)) == 3

    assert calculateTotalValues(treasures) == [
        ("Ruby", 360),
        ("Emerald", 400),
        ("Diamond", 300),
        ("Sapphire", 300),
        ("Pearl", 480)
    ]

    assert [
        treasure[0]
        for treasure in sortByTotalValue(treasures)
    ] == [
        "Pearl",
        "Emerald",
        "Ruby",
        "Diamond",
        "Sapphire"
    ]

    assert sortByName([]) == []

    assert sortByValue([]) == []

    assert filterTreasures([]) == []

    assert calculateTotalValues([]) == []

    assert sortByTotalValue([]) == []

    assert treasures == originalTreasures

    print("All automated tests passed successfully.")

    print("\nChallenge completed successfully!")
    print("Reward: The Crystal Key")


if __name__ == "__main__":
    main()
