# Week 5 - Task 2: Improved Password Protection

print("===== PASSWORD PROTECTION SYSTEM")

# The loop counts backwards from 3 to 1.
for attempts in range(3, 0, -1):

    # Set the correct password.
    password = "password123"

    passwordInput = input("Enter your password: ")

    # Check whether the password is correct.
    if passwordInput == password:
        print("You have successfully logged on.")
        break

    else:
        # Calculate the remaining attempts.
        remaining = attempts - 1

        if remaining == 0:
            print(
                "You are locked out of the system. "
                "Please contact the administrator."
            )

        else:
            print(
                "Incorrect password. "
                f"You have {remaining} attempts left."
            )

print("===== PROGRAM ENDED")
