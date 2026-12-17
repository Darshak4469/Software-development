# Week 5 - Task 3: Nested For Loops

# Shape 1: Display 10 X characters in a row.
print("===== SHAPE 1: HORIZONTAL LINE =====")

for i in range(10):
    print("X", end="")

print("\n")


# Shape 2: Rectangle 10 rows high and 20 wide.
print("===== SHAPE 2: RECTANGLE 10 x 20 =====")

for row in range(10):
    for col in range(20):
        print("X", end="")
    print()

print()


# Shape 3: Rectangle 10 rows high and 5 wide.
print("===== SHAPE 3: RECTANGLE 10 x 5 =====")

for row in range(10):
    for col in range(5):
        print("X", end="")
    print()

print()


# Shape 4: L Shape
print("===== SHAPE 4: L SHAPE =====")

for row in range(10):
    for col in range(5):
        print("X", end="")
    print()

for row in range(4):
    for col in range(15):
        print("X", end="")
    print()

print()


# Shape 5: T Shape
print("===== SHAPE 5: T SHAPE =====")

for row in range(4):
    for col in range(15):
        print("X", end="")
    print()

for row in range(10):

    # Print 5 leading spaces.
    for space in range(5):
        print(" ", end="")

    # Print the vertical stem.
    for col in range(5):
        print("X", end="")

    print()

print("\nProgram completed successfully.")
