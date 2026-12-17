# Week 5 - Task 1: Password Protection Program

attempts = 3

for i in range(3):

    # Set the correct password.
    password = "password123"

    # Ask the user to enter their password.
    passwordInput = input("Enter your password: ")

    # Check whether the password is correct.
    if passwordInput == password:
        print("You have successfully logged on.")

        # Stop the loop after successful login.
        break

    else:
        attempts -= 1

        if attempts == 0:
            print(
                "You are locked out of the system. "
                "Please contact the administrator "
                "for more information."
            )

        else:
            print(
                "Incorrect password. "
                f"You have {attempts} attempts left."
            )
