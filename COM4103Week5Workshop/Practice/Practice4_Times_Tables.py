# Week 5 - Practice 4: Times Tables

print("===== PRACTICE 4: TIMES TABLES =====")

# PART 1: Display the 12-times table.
print("\nPART 1: 12 TIMES TABLE\n")

for number in range(1, 13):
    result = 12 * number
    print(f"12 x {number} = {result}")


# PART 2: Display all times tables from 1 to 12.
print("\nPART 2: ALL TIMES TABLES (1 TO 12)")

# Outer loop selects the multiplication table.
for table in range(1, 13):

    print(f"\n===== {table} TIMES TABLE =====")

    for number in range(1, 13):

        result = table * number

        print(f"{table} x {number} = {result}")

print("\n===== PROGRAM COMPLETED =====")
