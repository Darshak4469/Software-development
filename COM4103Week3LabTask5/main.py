# Task 5: Calendar Program

import calendar
from datetime import datetime

print("===== CALENDAR PROGRAM")

# 1: Ask for a valid year.
while True:
    try:
        year = int(input("Enter a year: "))

        if 1 <= year <= 9999:
            break
        else:
            print(
                "Sorry, please enter a valid year "
                "between 1 and 9999."
            )

    except ValueError:
        print("Sorry, please enter a valid year.")

# 2: Display all months and dates.
print(f"\n===== CALENDAR FOR {year} =====")

for month in range(1, 13):

    # Find the number of days in the month.
    numberDays = calendar.monthrange(year, month)[1]

    # Get the full month name.
    monthName = datetime(year, month, 1).strftime("%B")

    print(f"\n{monthName}")
    print(f"{numberDays} days")

    # Display each date and its weekday.
    for day in range(1, numberDays + 1):

        shortDayName = datetime(
            year, month, day
        ).strftime("%a")

        print(
            f"{shortDayName} {day}",
            end=", " if day < numberDays else "\n"
        )

# 3: Find the weekday of the user's birth.
print("\n===== DAY OF BIRTH =====")

while True:
    try:
        birthDay = int(input("Enter your birth day: "))
        birthMonth = int(input("Enter your birth month: "))
        birthYear = int(input("Enter your birth year: "))

        # datetime validates the complete date.
        birthDate = datetime(
            birthYear, birthMonth, birthDay
        )

        break

    except ValueError:
        print(
            "Invalid date. Please enter a valid "
            "day, month and year."
        )

# Get the full weekday name.
dayName = birthDate.strftime("%A")

print(f"\nYou were born on a {dayName}.")
print("\n===== PROGRAM COMPLETED")
