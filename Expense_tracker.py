
from datetime import date

CATEGORIES = (
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Health",
    "Bills",
    "Entertainment",
    "Personal Care",
    "Other"
)

class Expense:
    def __init__(self, title, amount, category):
        self.title = title
        self.amount = amount
        self.category = category
        self.date = str(date.today())

    def display_expense(self):
        print("Expense Name:", self.title)
        print("Amount: Rs.", self.amount)
        print("Category:", self.category)
        print("Date:", self.date)

class ExpenseTracker:

    def __init__(self):
        self.expenses = []

    def add_expense(self):

        try:
            title = input("Enter expense name: ")

            if not title.strip():
                print("Expense name cannot be empty!")
                return

            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be positive!")
                return

            print("\nAvailable Categories:")

            for index, category in enumerate(CATEGORIES, start=1):
                print(index, ".", category)

            category_choice = int(
                input("Select category number: ")
            )

            if 1 <= category_choice <= len(CATEGORIES):
                category = CATEGORIES[category_choice - 1]
            else:
                print("Invalid category!")
                return
            expense = Expense(title, amount, category)

            self.expenses.append(expense)

            print("\nExpense added successfully!")

        except ValueError:
            print("Please enter valid input!")

    def view_expenses(self):

        if not self.expenses:
            print("No expenses found!")
            return

        print("\n===== ALL EXPENSES =====")

        for index, expense in enumerate(self.expenses, start=1):
            print("\nExpense Number:", index)
            expense.display_expense()

    def total_expense(self):

        total = 0

        for expense in self.expenses:
            total += expense.amount

        print("\nTotal Expense: Rs.", total)

    def search_expense(self):

        search_title = input("Enter expense name: ").lower()

        found = False

        for expense in self.expenses:

            if search_title in expense.title.lower():
                expense.display_expense()
                found = True

        if not found:
            print("Expense not found!")

    def delete_expense(self):

        if not self.expenses:
            print("No expenses to delete!")
            return

        self.view_expenses()

        try:
            choice = int(input("\nEnter expense number to delete: "))

            if 1 <= choice <= len(self.expenses):
                deleted = self.expenses.pop(choice - 1)
                print(deleted.title, "deleted successfully!")
            else:
                print("Invalid expense number!")

        except ValueError:
            print("Please enter a valid number!")

tracker = ExpenseTracker()

while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Search Expense")
    print("5. Delete Expense")
    print("6. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            tracker.add_expense()

        elif choice == 2:
            tracker.view_expenses()

        elif choice == 3:
            tracker.total_expense()

        elif choice == 4:
            tracker.search_expense()

        elif choice == 5:
            tracker.delete_expense()

        elif choice == 6:
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Select between 1 to 6.")

    except ValueError:
        print("Please enter a number!")