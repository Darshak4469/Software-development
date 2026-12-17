# Week 5 - Advanced Task: Draw More Shapes

# Get a valid height from the user.
while True:
    try:
        height = int(input("Enter shape height: "))

        if height > 0:
            break
        else:
            print("Height must be greater than zero.")

    except ValueError:
        print("Please enter a valid integer.")


# SHAPE 1: Increasing Triangle
print("\n===== SHAPE 1: TRIANGLE =====")

for row in range(1, height + 1):
    for col in range(row):
        print("X", end="")
    print()


# SHAPE 2: Centred Pyramid
print("\n===== SHAPE 2: PYRAMID =====")

for row in range(1, height + 1):

    # Leading spaces
    for space in range(height - row):
        print(" ", end="")

    # X characters
    for col in range(2 * row - 1):
        print("X", end="")

    print()


# SHAPE 3: V Shape
print("\n===== SHAPE 3: V SHAPE =====")

for row in range(height):

    # Leading spaces
    for space in range(row):
        print(" ", end="")

    # Left arm
    for col in range(4):
        print("X", end="")

    # Middle spaces
    for space in range(2 * (height - row - 1)):
        print(" ", end="")

    # Right arm
    for col in range(4):
        print("X", end="")

    print()


# SHAPE 4: Outline Triangle
print("\n===== OUTLINE TRIANGLE =====")

for row in range(1, height + 1):

    for col in range(1, row + 1):

        if col == 1 or col == row or row == height:
            print("X", end="")
        else:
            print(" ", end="")

    print()


# SHAPE 5: Outline Pyramid
print("\n===== OUTLINE PYRAMID =====")

for row in range(1, height + 1):

    for space in range(height - row):
        print(" ", end="")

    for col in range(1, 2 * row):

        if col == 1 or col == 2 * row - 1 or row == height:
            print("X", end="")
        else:
            print(" ", end="")

    print()

print("\nProgram completed successfully.")
