"""
PROJECT: Expense Tracker (Updated Version) 📊
DESCRIPTION:
An upgraded financial management application with advanced features including
adding, viewing, deleting, and searching expenses by category. It tracks total
spending, highlights the highest expense, and includes robust error handling
for a smooth command-line experience.
"""

# ============================================


# List to store all expenses
expenses = []


# Function to add a new expense
def add_expense():

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.\n")
            return

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()

        expense = {"amount": amount, "category": category, "description": description}

        expenses.append(expense)

        print("Expense added successfully!\n")

    except ValueError:
        print("Invalid input. Please enter a valid number.\n")


# Function to view all expenses
def view_expenses():

    if not expenses:
        print("No expenses found.\n")
        return

    print("\n========== ALL EXPENSES ==========")

    for index, expense in enumerate(expenses, start=1):

        print(f"\nExpense #{index}")
        print(f"Amount      : {expense['amount']}")
        print(f"Category    : {expense['category']}")
        print(f"Description : {expense['description']}")

    print()


# Function to calculate total spending
def total_spending():

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal Spending: {total}\n")


# Function to delete an expense
def delete_expense():

    if not expenses:
        print("No expenses found.\n")
        return

    view_expenses()

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):

            del expenses[number - 1]

            print("Expense deleted successfully!\n")

        else:
            print("Invalid expense number.\n")

    except ValueError:
        print("Invalid input. Please enter a valid number.\n")


# Function to search expenses by category
def search_category():

    if not expenses:
        print("No expenses found.\n")
        return

    category = input("Enter category to search: ").strip().lower()

    found = False

    print("\n========== SEARCH RESULTS ==========")

    for expense in expenses:

        if expense["category"].lower() == category:

            print(f"\nAmount      : {expense['amount']}")
            print(f"Category    : {expense['category']}")
            print(f"Description : {expense['description']}")

            found = True

    if not found:
        print("No matching expenses found.")

    print()


# Function to show highest expense
def highest_expense():

    if not expenses:
        print("No expenses found.\n")
        return

    highest = expenses[0]

    for expense in expenses:

        if expense["amount"] > highest["amount"]:
            highest = expense

    print("\n========== HIGHEST EXPENSE ==========")
    print(f"Amount      : {highest['amount']}")
    print(f"Category    : {highest['category']}")
    print(f"Description : {highest['description']}\n")


# Function to show total number of expenses
def total_expenses():

    print(f"\nTotal Expenses Recorded: {len(expenses)}\n")


# Main Program Loop
while True:

    print("========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Spending")
    print("4. Delete Expense")
    print("5. Search Expenses by Category")
    print("6. Show Highest Expense")
    print("7. Show Expense Count")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_spending()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        search_category()

    elif choice == "6":
        highest_expense()

    elif choice == "7":
        total_expenses()

    elif choice == "8":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.\n")
