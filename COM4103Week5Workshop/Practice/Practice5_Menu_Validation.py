# Week 5 - Practice 5: Menu with Input Validation

print("===== MAIN MENU =====")

while True:

    print("\nPlease select an option:")
    print("1. View Profile")
    print("2. View Courses")
    print("3. View Results")
    print("4. Contact Support")
    print("5. Exit")

    try:
        # Ask the user to enter a choice.
        choice = int(input("\nEnter your choice (1-5): "))

        if choice < 1 or choice > 5:
            print("Error! Please select a number from 1 to 5.")
            continue

        # Valid choice entered.
        print("\nValid choice selected!")

        if choice == 1:
            print("You selected: View Profile")

        elif choice == 2:
            print("You selected: View Courses")

        elif choice == 3:
            print("You selected: View Results")

        elif choice == 4:
            print("You selected: Contact Support")

        elif choice == 5:
            print("You selected: Exit")

        break

    except ValueError:
        print("Error! Please enter a valid whole number.")

print("\n===== PROGRAM COMPLETED =====")
