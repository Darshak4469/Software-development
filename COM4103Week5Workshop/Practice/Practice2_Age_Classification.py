# Week 5 - Practice 2: Age Classification

print("===== AGE CLASSIFICATION SYSTEM =====")

# Ask the user for their age.
while True:
    try:
        age = int(input("Enter your age: "))

        # Check that the age is not negative.
        if age < 0:
            print("Invalid age. Please enter a positive age.")

        else:
            break

    except ValueError:
        print("Invalid input. Please enter a whole number.")

# Classify the user based on their age.
if age < 18:
    print("You are classified as a child.")

elif age < 65:
    print("You are classified as an adult.")

else:
    print("You are classified as a pensioner.")

print("===== PROGRAM COMPLETED =====")
