# ==========================================
# PROJECT: PERSONAL EXPENSE TRACKER
# Goal: Use Python Basics to manage a budget
# ==========================================

# 1. INITIALIZATION (Variables & Data Types)
# ------------------------------------------
user_name = "Future Engineer"       # String
starting_budget = 1000.0             # Float
current_balance = starting_budget    # Float
is_active = True                     # Boolean

print(f"--- Welcome to the Expense Tracker, {user_name}! ---")
print(f"Starting Budget: ${starting_budget}")
print("-" * 40)

# 2. DEFINING TOOLS (Lambda Functions)
# ------------------------------------------
# Tool to add 10% tax to a price
add_tax = lambda price: price * 1.10

# Tool to apply a custom discount (e.g., 20% off)
apply_discount = lambda price, percent: price - (price * (percent / 100))


# 3. RECORDING EXPENSES (Arithmetic Operators)
# ------------------------------------------

# Item 1: A necessary electronic gadget
item1_name = "Mechanical Keyboard"
item1_base_price = 80.0
item1_final_price = add_tax(item1_base_price) # Using lambda to add tax

# Update Balance
current_balance = current_balance - item1_final_price

# Item 2: A non-essential subscription
item2_name = "Streaming Service"
item2_base_price = 15.0
# Let's say we have a 20% discount code!
item2_final_price = apply_discount(item2_base_price, 20)

# Update Balance
current_balance = current_balance - item2_final_price


# 4. ANALYSIS & LOGIC (Comparison & Logical Operators)
# ------------------------------------------

# Is the budget getting low? (Less than 10% of start)
low_balance_warning = current_balance < (starting_budget * 0.10)

# Can we still afford a coffee ($5.00)?
can_afford_coffee = current_balance >= 5.00

# 5. FINAL REPORT (Output)
# ------------------------------------------
print(f"Item 1: {item1_name} (Incl. Tax)  | Cost: ${item1_final_price:.2f}")
print(f"Item 2: {item2_name} (Discounted) | Cost: ${item2_final_price:.2f}")
print("-" * 40)
print(f"Remaining Balance: ${current_balance:.2f}")
print(f"Warning: Low Balance? {low_balance_warning}")
print(f"Can you afford a coffee? {can_afford_coffee}")
print("-" * 40)

# This confirms we used the None keyword to 'reset' a temporary variable
temp_calculation = None