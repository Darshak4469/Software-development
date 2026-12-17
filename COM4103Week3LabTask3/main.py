# Task 3: Numeric Input Validation

from datetime import datetime

# Get the current year for approximate age calculation.
current_year = datetime.now().year

while True:
    try:
        birth_year = int(input("What year were you born? "))

        # Check whether the year is within the valid range.
        if 1900 <= birth_year <= 2011:
            break
        else:
            print("Sorry, please enter a valid year.")

    except ValueError:
        # Handle non-numeric input.
        print("Sorry, please enter a valid year.")

# Calculate the approximate age.
age = current_year - birth_year

# Display the result.
print(f"You are about {age} years old.")
