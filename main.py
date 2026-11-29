
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


# Load expenses from JSON file
def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Error reading expense file.")
        return []


# Save expenses to JSON file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense():
    expenses = load_expenses()

    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        category = input("Enter category: ").strip()

        if not category:
            print("Category cannot be empty.")
            return

        description = input("Enter description: ").strip()

        date = input("Enter date (YYYY-MM-DD): ").strip()
        datetime.strptime(date, "%Y-%m-%d")

        expense = {
            "id": max([item.get("id", 0) for item in expenses], default=0) + 1,
            "amount": amount,
            "category": category,
            "description": description,
            "date": date
        }

        expenses.append(expense)
        save_expenses(expenses)

        print("\nExpense added successfully!")

    except ValueError:
        print("Invalid input! Please enter valid amount and date.")


# View all expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n========== ALL EXPENSES ==========")

    for expense in expenses:
        print(f"\nID          : {expense['id']}")
        print(f"Amount      : Rs.{expense['amount']:.2f}")
        print(f"Category    : {expense['category']}")
        print(f"Description : {expense['description']}")
        print(f"Date        : {expense['date']}")


# Delete an expense
def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses available to delete.")
        return

    view_expenses()

    try:
        expense_id = int(input("\nEnter expense ID to delete: "))

        updated_expenses = [
            expense for expense in expenses
            if expense["id"] != expense_id
        ]

        if len(updated_expenses) == len(expenses):
            print("Expense ID not found.")
        else:
            save_expenses(updated_expenses)
            print("Expense deleted successfully!")

    except ValueError:
        print("Invalid ID! Please enter a number.")


# Category-wise expense summary
def category_summary():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        category_totals[category] = category_totals.get(category, 0) + amount

    print("\n====== CATEGORY-WISE SUMMARY ======")

    for category, total in category_totals.items():
        print(f"{category}: Rs.{total:.2f}")


# Monthly expense summary
def monthly_summary():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.")
        return

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format! Use YYYY-MM.")
        return

    monthly_total = 0
    category_totals = {}

    for expense in expenses:
        if expense["date"].startswith(month):
            monthly_total += expense["amount"]

            category = expense["category"]
            category_totals[category] = (
                category_totals.get(category, 0) + expense["amount"]
            )

    print(f"\n====== MONTHLY SUMMARY: {month} ======")
    print(f"Total Expenses: Rs.{monthly_total:.2f}")

    if category_totals:
        print("\nCategory-wise Breakdown:")

        for category, total in category_totals.items():
            print(f"{category}: Rs.{total:.2f}")
    else:
        print("No expenses recorded for this month.")

# Main menu

def main():
    while True:
        print("\n====================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("====================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Delete Expense")
        print("4. Category-wise Summary")
        print("5. Monthly Summary")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            monthly_summary()
        elif choice == "6":
            print("\nThank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()

