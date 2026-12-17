# Week 5 - Advanced Task: Calendar Program

import calendar
from datetime import datetime

print("===== CALENDAR PROGRAM =====")

# Ask the user for a valid year.
while True:
    try:
        year = int(input("Enter a year: "))

        if 1 <= year <= 9999:
            break
        else:
            print("Enter a year between 1 and 9999.")

    except ValueError:
        print("Please enter a valid integer year.")

# Display all twelve months.
for month in range(1, 13):

    # Get the month name.
    monthName = datetime(
        year, month, 1
    ).strftime("%B")

    # Find the number of days.
    numberDays = calendar.monthrange(
        year, month
    )[1]

    print(f"\n{monthName}")
    print("Mon Tue Wed Thu Fri Sat Sun")

    # Monday = 0, Sunday = 6.
    weekDay = datetime(
        year, month, 1
    ).weekday()

    # Display -- for days before the first date.
    for i in range(weekDay):
        print(" -- ", end="")

    # Print every day of the month.
    for day in range(1, numberDays + 1):

        print(f" {day:02} ", end="")

        # Move to the next weekday.
        weekDay = (weekDay + 1) % 7

        # Start a new row after Sunday.
        if weekDay == 0:
            print()

    # Finish any incomplete final row.
    if weekDay != 0:
        print()

print("\n===== PROGRAM COMPLETED =====")
