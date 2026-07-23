# ==========================================
# Personal expense tracker
# beginner version
# Author: Athar Yasin
# """
'''
PROJECT: Expense Tracker 💰
DESCRIPTION:
A financial management script that allows users to log, track, and categorize
their daily expenses. Calculates total spending..
"""
'''

# ==========================================


# list to store all expenses
expenses = []


# function to add a new expense
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description: ")

    expense = {"amount": amount, "category": category, "description": description}
    expenses.append(expense)

    print("Expense added successfully!\n")


# function to display all expenses
def view_expenses():
    if len(expenses) == 0:
        print("No expenses found.\n")
        return
    print("\n------ All Expenses ------")

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense #{index}")
        print(f"Amount: {expense['amount']}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")
    print()


# function to calculate total spending
def total_spending():
    total = 0
    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal spending: {total}\n")


# main program loop
while True:
    print("====== Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Spending")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_spending()

    elif choice == "4":
        print("thanks for using Expense Tracker")
        break
    else:
        print("Invalid choice!......Try again.")

# end
