# Week 5 - Task 4: Nested Number Grid

print("===== NESTED NUMBER GRID =====")

# Define the number of rows and columns.
rows = 5
columns = 7

number = 1

# Outer loop controls the rows.
for i in range(rows):

    # Inner loop controls the columns.
    for j in range(columns):

        # Print each number using two digits.
        print("{0:02} ".format(number), end="")

        # Move to the next number.
        number += 1

    # Move to the next row.
    print()

print("\nProgram completed successfully.")
