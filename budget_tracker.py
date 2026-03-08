# Simple Budget Tracker

print("=== Monthly Budget Tracker ===")

# Ask for total monthly budget
while True:
    try:
        total_budget = float(input("Enter your total monthly budget (LKR): "))
        if total_budget < 0:
            print("Budget cannot be negative. Try again.")
            continue
        break
    except ValueError:
        print("Invalid input! Please enter a number.")

# Initialize remaining balance
balance = total_budget

# Enter expenses repeatedly
while True:
    print("\nEnter your expenses (type 'done' to finish):")
    
    # Ask for 3 expenses at a time
    for i in range(1, 4):
        expense_input = input(f"Expense {i}: ")
        
        if expense_input.strip().lower() == "done":
            break
        
        try:
            expense = float(expense_input)
            if expense < 0:
                print("Expense cannot be negative. Skipping this entry.")
                continue
            balance -= expense
        except ValueError:
            print("Invalid input! Please enter a number. Skipping this entry.")
    
    # Show remaining balance
    print(f"\nRemaining Balance: {balance:.2f} LKR")
    
    # Warning for low funds
    if balance < 500:
        print("Warning: Low Funds")
    
    # Check if user wants to stop entering expenses
    done_input = input("\nDo you want to add more expenses? (yes/done): ")
    if done_input.strip().lower() == "done":
        break

print("\n=== Budget Tracker Summary ===")
print(f"Total Budget   : {total_budget:.2f} LKR")
print(f"Remaining Fund : {balance:.2f} LKR")
if balance < 500:
    print("Warning: Low Funds")
print("Thank you for using the Budget Tracker!")
