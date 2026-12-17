# Demonstrating for loops and number sequences

# Display numbers from 1 to 10
print("Numbers from 1 to 10:")
for number in range(1, 11):
    print(number, end=", ")

print("\n")

# Display odd numbers from 9 to 49
print("Odd numbers from 9 to 49:")
for number in range(9, 50, 2):
    print(number, end=", ")

print("\n")

# Display even numbers from 100 down to 52
# 50 is excluded as required by the worksheet
print("Even numbers from 100 down to 50 (excluding 50):")
for number in range(100, 50, -2):
    print(number, end=", ")

print()
