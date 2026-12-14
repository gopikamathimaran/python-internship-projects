import csv
import os
from datetime import datetime

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")

FIELDS = ["date", "category", "description", "amount"]

CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# Save a new expense
def save_expense(row):
    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)

    print("\nExpense saved successfully!")


# Load all expenses from CSV file
def load_expenses():
    create_file()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


# Add a new expense
def add_expense():
    print("\n--- Add Expense ---")

    date_input = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date_input, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD format.")
        return

    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"{i}. {category}")

    try:
        choice = int(input("Choose category (1-5): "))
        if choice < 1 or choice > len(CATEGORIES):
            print("Invalid category choice!")
            return
    except ValueError:
        print("Please enter a valid number!")
        return

    category = CATEGORIES[choice - 1]

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Negative amount is not allowed!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": date_input,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)


# Display expenses in a table
def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 75)
    print(f"{'Date':<12} {'Category':<12} {'Description':<25} {'Amount':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<12} "
            f"{expense['category']:<12} "
            f"{expense['description']:<25} "
            f"{float(expense['amount']):>12.2f}"
        )

    print("-" * 75)


# View all expenses
def view_expenses():
    print("\n--- All Expenses ---")
    expenses = load_expenses()
    display_expenses(expenses)


# Filter expenses
def filter_expenses():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses available to filter.")
        return

    print("\n--- Filter Expenses ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ").strip()

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month! Use YYYY-MM format.")
            return

        filtered = [
            expense for expense in expenses
            if expense["date"][:7] == month
        ]

    else:
        print("Invalid choice!")
        return

    display_expenses(filtered)


# Show category-wise summary
def show_summary():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses available for summary.")
        return

    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    grand_total = sum(totals.values())

    biggest_expense = max(
        expenses,
        key=lambda expense: float(expense["amount"])
    )

    print("\n--- Expense Summary ---")
    print("\nCategory-wise Total:")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    print(f"\nGrand Total: Rs. {grand_total:.2f}")

    print(
        f"Biggest Expense: Rs. "
        f"{float(biggest_expense['amount']):.2f}"
    )
    print(
        f"Description: {biggest_expense['description']}"
    )


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Summary")
        print("5. Quit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Please enter 1 to 5.")


# Start the program
if __name__ == "__main__":
    main()