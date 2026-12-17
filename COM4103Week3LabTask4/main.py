# Week 3 Lab - Task 4: Calculator Program

while True:

    print("\n ===SIMPLE CALCULATOR")

    # Ask the user to select an operation.
    operation = input(
        "Which operation do you want (+, -, *, /)? "
    )

    # Validate the selected operation.
    while operation not in ["+", "-", "*", "/"]:
        print("Invalid operation. Please try again.")
        operation = input(
            "Which operation do you want (+, -, *, /)? "
        )

    # Validate numeric input using try-except.
    while True:
        try:
            userNum1 = float(input("Enter first number: "))
            userNum2 = float(input("Enter second number: "))
            break

        except ValueError:
            print("Error: Please enter valid numbers.")

    # Perform the selected calculation.
    if operation == "+":
        userTotal = userNum1 + userNum2

    elif operation == "-":
        userTotal = userNum1 - userNum2

    elif operation == "*":
        userTotal = userNum1 * userNum2

    elif operation == "/":

        try:
            userTotal = userNum1 / userNum2

        except ZeroDivisionError:
            print("Error: You cannot divide by zero.")
            userTotal = None

    # Display the result if calculation succeeded.
    if userTotal is not None:
        print(
            f"{userNum1} {operation} {userNum2} = {userTotal}"
        )

    # Ask whether the user wants another calculation.
    yesNo = input(
        "Do you want another go (y/n): "
    ).lower()

    # Validate yes/no input with a regular while loop.
    while yesNo != "y" and yesNo != "n":
        print("Sorry, you must answer 'y' or 'n'.")
        yesNo = input(
            "Do you want another go (y/n): "
        ).lower()

    # Exit the calculator when the user enters n.
    if yesNo == "n":
        print("Thank you for using the calculator.")
        break
