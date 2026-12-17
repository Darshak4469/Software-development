# Task 2: Text Input Validation

# Ask the user to confirm record deletion.
while True:
    answer = input(
        "Are you sure you want to delete the record? (y/n) "
    ).strip().lower()

    # Check whether the input is valid.
    if answer == "y" or answer == "n":
        break

    # Display an error for invalid input.
    print("Sorry, you must answer 'y' or 'n'.")

# Display the result based on the user's choice.
if answer == "y":
    print("Record was deleted.")
else:
    print("Record was not deleted.")
