# Define the User class to store data for each individual customer
class User:
    # Constructor runs automatically when a new User object is created
    def __init__(self, name, email, password, balance):
        # Store the user's full name inside the object
        self.name = name
        # Store the user's email inside the object
        self.email = email
        # Store the user's login password inside the object
        self.password = password
        # Store the user's account balance inside the object
        self.balance = balance
        # Set MPIN to None initially because the user hasn't created one yet
        self.mpin = None


# Define the BankSystem class to manage all users and banking operations
class BankSystem:
    # Constructor initializes the bank's storage and login state
    def __init__(self):
        # Create an empty dictionary to store all users as {email: User_object}
        self.users = {}
        # Keep track of the currently logged-in user (None means nobody is signed in)
        self.current_user = None

    # Method to create and store a new user account
    def create_user(self):
        # Print a simple heading
        print("\n--- CREATE NEW USER ---")
        # Take the user's name as input
        name = input("Enter name: ")
        # Take the user's email as input
        email = input("Enter email: ")

        # Check if this email already exists as a key in the self.users dictionary
        if email in self.users:
            # Show error message and stop the method using return
            print("User already exists! Please sign in.")
            return

        # Take password input from the user
        password = input("Create password: ")
        # Take starting balance input and convert it from string to float
        balance = float(input("Enter initial deposit: "))

        # Create a new User object using the User class
        new_user = User(name, email, password, balance)
        # Save the new User object inside the self.users dictionary using email as key
        self.users[email] = new_user
        # Confirm account creation
        print("Account created successfully! Please sign in.")

    # Method to authenticate and sign in an existing user
    def sign_in(self):
        # Print a simple heading
        print("\n--- EXISTING USER SIGN IN ---")
        # Ask for registered email
        email = input("Enter email: ")
        # Ask for account password
        password = input("Enter password: ")

        # Check if the email exists in dictionary AND the stored password matches
        if email in self.users and self.users[email].password == password:
            # Set current_user to that User object so they are now logged in
            self.current_user = self.users[email]
            # Greet the user by name
            print("Welcome,", self.current_user.name)
        else:
            # Print error if email is not found or password is wrong
            print("Invalid email or password!")

    # Method to set a new MPIN or reset an existing MPIN
    def set_reset_mpin(self):
        # Print a simple heading
        print("\n--- SET / RESET MPIN ---")
        # Check if the user has NOT set an MPIN yet
        if self.current_user.mpin is None:
            # Ask the user to enter a new 4-digit MPIN
            new_pin = input("Enter new 4-digit MPIN: ")
            # Verify that the PIN has 4 characters and contains only numbers
            if len(new_pin) == 4 and new_pin.isdigit():
                # Save the new MPIN inside the current user's object
                self.current_user.mpin = new_pin
                print("MPIN set successfully!")
            else:
                print("Error: MPIN must be 4 digits.")
        # If an MPIN is already set, enter reset mode
        else:
            # Ask for the account password first for security
            pwd = input("Enter account password to reset MPIN: ")
            # Verify that the entered password matches the user's password
            if pwd == self.current_user.password:
                # Ask for the new 4-digit MPIN
                new_pin = input("Enter new 4-digit MPIN: ")
                # Check that the new MPIN is 4 digits
                if len(new_pin) == 4 and new_pin.isdigit():
                    # Update the stored MPIN
                    self.current_user.mpin = new_pin
                    print("MPIN reset successfully!")
                else:
                    print("Error: MPIN must be 4 digits.")
            else:
                print("Wrong password!")

    # Helper method to verify MPIN before balance, deposit, or withdrawal
    def check_mpin(self):
        # Block the action if the user hasn't set an MPIN yet
        if self.current_user.mpin is None:
            print("Please set your MPIN first!")
            # Return False to stop the transaction
            return False

        # Ask user to enter their MPIN
        pin = input("Enter your 4-digit MPIN: ")
        # Compare entered MPIN with stored MPIN
        if pin == self.current_user.mpin:
            # Return True if MPIN matches
            return True
        else:
            print("Incorrect MPIN!")
            # Return False if MPIN is wrong
            return False

    # Method to display the user's current balance
    def check_balance(self):
        # Only show balance if check_mpin() returns True
        if self.check_mpin():
            print("Available Balance:", self.current_user.balance)

    # Method to add money to the user's balance
    def deposit(self):
        # Verify MPIN first
        if self.check_mpin():
            # Ask for the deposit amount and convert to float
            amount = float(input("Enter deposit amount: "))
            # Make sure the amount is positive
            if amount > 0:
                # Add the amount to the current user's balance
                self.current_user.balance += amount
                print("Deposited! New Balance:", self.current_user.balance)
            else:
                print("Amount must be greater than 0.")

    # Method to subtract money from the user's balance
    def withdraw(self):
        # Verify MPIN first
        if self.check_mpin():
            # Ask for the withdrawal amount and convert to float
            amount = float(input("Enter withdrawal amount: "))
            # Check that amount is greater than 0
            if amount <= 0:
                print("Amount must be greater than 0.")
            # Check if user has enough money in their account
            elif amount > self.current_user.balance:
                print("Insufficient balance!")
            else:
                # Subtract the amount from the current user's balance
                self.current_user.balance -= amount
                print("Withdrawn! Remaining Balance:", self.current_user.balance)

    # Method to view user profile, change password, or delete account
    def profile(self):
        # Print profile details from self.current_user attributes
        print("\n--- USER PROFILE ---")
        print("Name    :", self.current_user.name)
        print("Email   :", self.current_user.email)
        print("Balance :", self.current_user.balance)
        print("MPIN    :", self.current_user.mpin)
        # Show profile sub-menu options
        print("\n1. Change Password")
        print("2. Delete Account")
        print("3. Back")
        # Take user's choice
        choice = input("Choose option (1-3): ")

        # Option 1: Change Password
        if choice == "1":
            # Verify old password first
            old_pwd = input("Enter current password: ")
            if old_pwd == self.current_user.password:
                # Ask for new password and update self.current_user.password
                new_pwd = input("Enter new password: ")
                self.current_user.password = new_pwd
                print("Password changed successfully!")
            else:
                print("Wrong current password!")

        # Option 2: Delete Account
        elif choice == "2":
            # Verify password before deleting the account
            pwd = input("Enter password to confirm deletion: ")
            if pwd == self.current_user.password:
                # Remove the user from the self.users dictionary using del
                del self.users[self.current_user.email]
                # Set current_user back to None so they are logged out
                self.current_user = None
                print("Account deleted permanently!")
            else:
                print("Wrong password! Account not deleted.")

    # Main loop that controls the entire program flow
    def run(self):
        # Run continuously until the user selects Exit
        while True:
            # If nobody is signed in, show the Login / Registration menu
            if self.current_user is None:
                print("\n=== MINI BANKING SYSTEM ===")
                print("1. New User (Create Account)")
                print("2. Existing User (Sign In)")
                print("3. Exit")
                # Take user choice
                choice = input("Enter choice (1-3): ")

                # Call the matching method based on user choice
                if choice == "1":
                    self.create_user()
                elif choice == "2":
                    self.sign_in()
                elif choice == "3":
                    print("Goodbye!")
                    # Break out of the while loop to end the program
                    break
                else:
                    print("Invalid choice!")

            # If a user IS signed in, show the Banking Menu
            else:
                print("\n=== BANKING MENU ===")
                print("1. Check Balance")
                print("2. Deposit")
                print("3. Withdraw")
                print("4. Set / Reset MPIN")
                print("5. Profile (Details / Change Password / Delete User)")
                print("6. Sign Out")
                # Take user choice
                choice = input("Enter choice (1-6): ")

                # Call the matching banking method
                if choice == "1":
                    self.check_balance()
                elif choice == "2":
                    self.deposit()
                elif choice == "3":
                    self.withdraw()
                elif choice == "4":
                    self.set_reset_mpin()
                elif choice == "5":
                    self.profile()
                elif choice == "6":
                    # Reset current_user to None to sign out
                    self.current_user = None
                    print("Signed out successfully!")
                else:
                    print("Invalid choice!")


# Create an object of the BankSystem class
bank = BankSystem()
# Call the run() method to start the program
bank.run()
