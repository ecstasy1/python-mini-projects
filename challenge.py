# Store the username and password that the user is supposed to enter
correct_username = "admin"
correct_password = "1234"


# Keep track of how many username attempts the user has made
username_attempt = 0

# Keep track of whether the correct username was entered
username_correct = False

# Keep asking for the username while attempts remain and the username is not correct
while username_attempt < 4 and username_correct == False:
    # Ask the user to enter their username
    username = input("Enter username: ")

    # Add 1 to the number of username attempts
    username_attempt += 1

    # Check if the username entered is correct
    if username == correct_username:
        print("Username correct.")

        # Remember that the username stage was completed successfully
        username_correct = True

    # If the username is incorrect, check if attempts are still available
    elif username_attempt < 4:
        print("Incorrect username. Try again.")

    # If the username is incorrect and no attempts remain
    else:
        print("Account locked.")


# Keep track of how many password attempts the user has made
password_attempt = 0

# Only start the password stage if the username was entered correctly
if username_correct == True:

    # Keep asking for the password while attempts remain
    while password_attempt < 4:
        # Ask the user to enter their password
        password = input("Enter password: ")

        # Add 1 to the number of password attempts
        password_attempt += 1

        # Check if the password entered is correct
        if password == correct_password:
            print("Login successful!")

            # Stop the password loop because the correct password was entered
            break

        # If the password is incorrect, check if attempts are still available
        elif password_attempt < 4:
            print("Incorrect password. Try again.")

        # If the password is incorrect and no attempts remain
        else:
            print("Account locked.")