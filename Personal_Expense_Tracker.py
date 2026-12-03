import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"

CATEGORIES = ("Food", "Travel", "Shopping", "Education", "Health", "Other")

category_set = set(CATEGORIES)

def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Title", "Amount", "Category", "Date"])

def load_expenses():
    expenses = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expenses.append(row)

    return expenses

def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["ID", "Title", "Amount", "Category", "Date"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)

def add_expense():
    try:
        expenses = load_expenses()

        title = input("Enter expense name: ")

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        print("\nAvailable Categories:")

        for category in CATEGORIES:
            print("-", category)

        category = input("Enter category: ").title()

        if category not in category_set:
            print("Invalid category!")
            return

        # Generate unique ID
        if expenses:
            expense_id = max(int(item["ID"]) for item in expenses) + 1
        else:
            expense_id = 1

        expense = {
            "ID": str(expense_id),
            "Title": title,
            "Amount": str(amount),
            "Category": category,
            "Date": str(date.today())
        }

        expenses.append(expense)
        save_expenses(expenses)

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")

    except Exception as error:
        print("Error:", error)


# 6. Function to View Expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("\n------ All Expenses ------")

    for expense in expenses:
        print("\nID:", expense["ID"])
        print("Title:", expense["Title"])
        print("Amount: Rs.", expense["Amount"])
        print("Category:", expense["Category"])
        print("Date:", expense["Date"])


def update_expense():
    try:
        expenses = load_expenses()

        expense_id = input("Enter expense ID to update: ")

        found = False

        for expense in expenses:
            if expense["ID"] == expense_id:
                new_amount = float(input("Enter new amount: "))

                if new_amount <= 0:
                    print("Amount must be greater than zero!")
                    return

                expense["Amount"] = str(new_amount)
                found = True
                break

        if found:
            save_expenses(expenses)
            print("Expense updated successfully!")
        else:
            print("Expense ID not found!")

    except ValueError:
        print("Please enter a valid amount!")

    except Exception as error:
        print("Error:", error)


# 8. Function to Delete Expense
def delete_expense():
    expenses = load_expenses()

    expense_id = input("Enter expense ID to delete: ")

    updated_expenses = [
        expense for expense in expenses
        if expense["ID"] != expense_id
    ]

    if len(updated_expenses) < len(expenses):
        save_expenses(updated_expenses)
        print("Expense deleted successfully!")
    else:
        print("Expense ID not found!")


# 9. Function to Calculate Total
def total_expense():
    expenses = load_expenses()

    total = 0

    for expense in expenses:
        total += float(expense["Amount"])

    print("Total Expense: Rs.", total)


# 10. Function to Search Expense
def search_expense():
    expenses = load_expenses()

    search_title = input("Enter expense name to search: ").lower()

    found = False

    for expense in expenses:
        if search_title in expense["Title"].lower():
            print(expense)
            found = True

    if not found:
        print("Expense not found!")


# 11. Main Function
def main():

    create_file()

    # While Loop
    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Total Expense")
        print("6. Search Expense")
        print("7. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            # if-elif-else
            if choice == 1:
                add_expense()

            elif choice == 2:
                view_expenses()

            elif choice == 3:
                update_expense()

            elif choice == 4:
                delete_expense()

            elif choice == 5:
                total_expense()

            elif choice == 6:
                search_expense()

            elif choice == 7:
                print("Thank you for using Expense Tracker!")
                break

            else:
                print("Invalid choice! Please select 1 to 7.")

        except ValueError:
            print("Please enter a number!")


# Program Execution
if __name__ == "__main__":
    main()