# --- Personal Budget Calculator ---

# 1. Taking user input
income = float(input("Enter your monthly income: "))

print("\nEnter your monthly expenses:")
rent = float(input("  Rent: "))
food = float(input("  Food: "))
transport = float(input("  Transport: "))
entertainment = float(input("  Entertainment: "))

# 2. Calculate total expenses
total_expenses = rent + food + transport + entertainment

# 3. Calculate remaining balance
balance = income - total_expenses

# 4. Calculate percentage spent per category
percent_rent = (rent / income) * 100
percent_food = (food / income) * 100
percent_transport = (transport / income) * 100
percent_entertainment = (entertainment / income) * 100

# 5. Display Results
print("\n" + "="*40)
print("         PERSONAL BUDGET SUMMARY")
print("="*40)

print(f"Monthly Income: ${income:.2f}")
print(f"Total Expenses: ${total_expenses:.2f}")
print(f"Remaining Balance: ${balance:.2f}")
print("-"*40)

print("PERCENTAGE SPENT PER CATEGORY:")
print(f"  Rent:          {percent_rent:.1f}%")
print(f"  Food:          {percent_food:.1f}%")
print(f"  Transport:     {percent_transport:.1f}%")
print(f"  Entertainment: {percent_entertainment:.1f}%")
print("="*40)

# 6. Overspending warning
if total_expenses > income:
    print("\n⚠️ WARNING: Your expenses exceed your income!")
elif balance < income * 0.2:
    print("\n⚠️ NOTE: Your remaining balance is less than 20% of your income.")
else:
    print("\n✔ Your spending is within a healthy range!")


'''
What This Project Demonstrates

Input handling

Arithmetic operations

Percent calculations

Conditional statements

Clear formatting

Real-world logic (budget tracking)
'''