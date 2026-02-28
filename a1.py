# Name: Elise Joly
# Student Number: 1366610

# Part 1: Monthly Expenses

my_expenses = {}  # dictionary with string keys and float values

while True:
    expense_name = input("Enter the name of your expense (e.g., rent, food, transport, insurance, clothes): ")
    expense_amount = float(input(f"Enter the monthly amount for {expense_name}: "))
    
    my_expenses[expense_name] = expense_amount

    add_more = input("Would you like to add another expense? (Y/N): ")
    if add_more.lower() == 'n':
        break
    elif add_more.lower() != 'y':
        print("Invalid input. Stopping expense entry.")
        break


def calculate_expenses(expenses_dict):
    return sum(expenses_dict.values())


total_expenses = calculate_expenses(my_expenses)

print(f"My total monthly expenses are: ${total_expenses:.2f}")


# Part 2: Monthly Income

while True:
    regular_income = float(input("Enter your regular monthly income: "))
    if regular_income < 0:
        print("Income cannot be negative. Please enter a valid amount.")
    else:
        break

while True:
    gig_income = float(input("Enter your gig or side income for the month: "))
    if gig_income < 0:
        print("Income cannot be negative. Please enter a valid amount.")
    else:
        break

total_income = regular_income + gig_income 

print(f"My total monthly income is: ${total_income:.2f}")


# Part 3: Monthly Cashflow


monthly_cashflow = total_income - total_expenses

print(f"My monthly cashflow is: ${monthly_cashflow:.2f}")


def get_warning(monthly_cashflow):
    if monthly_cashflow > 0:
        return None
    elif monthly_cashflow == 0:
        return "Warning: I have to be very careful with my spendings!"
    else:
        return "Danger: Debt! Reduce spendings or increase income!"


warning_message = get_warning(monthly_cashflow)

if warning_message:
    print(warning_message)
