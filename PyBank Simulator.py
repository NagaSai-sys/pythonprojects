"""Requirements
Functions: Create functions for check_balance(), deposit(amount), and withdraw(amount).

Conditionals: Validate if a withdrawal amount is greater than the current balance.

Loops: Use a while loop so the user can perform multiple transactions without restarting the script."""

# 1. Setup initial state
current_balance = 20000.0

def check_balance(balance):
    print("Current Balance: ${0:.2f}".format(balance))

# 2. Define the 'worker' functions
def withdraw(amount, balance):
    if amount > balance:
        print("Error: Insufficient funds!")
        return balance
    new_balance = balance - amount
    return new_balance

def deposit(amount, balance):
    new_balance = balance + amount
    return new_balance

# 3. Main logic
user_action = input("Enter 'withdraw' or 'deposit': ").lower()

if user_action == "withdraw":
    # We update the variable by catching the 'return' value
    current_balance = withdraw(5000, current_balance)
    print(f"Current Balance after withdrawal: ${current_balance:.2f}")
    check_balance(current_balance)

elif user_action == "deposit":
    current_balance = deposit(1200, current_balance)
    print(f"Current Balance after deposit: ${current_balance:.2f}")
    check_balance(current_balance)

else:
    print("Invalid action selected.")