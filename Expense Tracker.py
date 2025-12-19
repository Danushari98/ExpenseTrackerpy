import csv
from datetime import datetime

FILE = "expenses.csv"


class ExpenseTracker:
    def __init__(self):
        self.headers = ["Date", "Category", "Amount", "Note"]
        self.initialize_file()

    def initialize_file(self):
        try:
            with open(FILE, "x", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(self.headers)
        except FileExistsError:
            pass

    def add_expense(self):
        category = input("Category: ")
        amount = input("Amount: ")
        note = input("Note: ")

        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([datetime.now().strftime("%Y-%m-%d"), category, amount, note])

        print("Expense added successfully!")

    def view_expenses(self):
        try:
            with open(FILE, "r") as f:
                reader = csv.reader(f)
                next(reader)

                for row in reader:
                    print(row)
        except FileNotFoundError:
            print("No expenses recorded yet!")

    def total_expense(self):
        total = 0
        try:
            with open(FILE, "r") as f:
                reader = csv.reader(f)
                next(reader)

                for r in reader:
                    total += float(r[2])
        except:
            pass

        print(f"Total Expense: ₹{total}")


def main():
    et = ExpenseTracker()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Exit")

        ch = input("Enter Option: ")

        if ch == "1":
            et.add_expense()
        elif ch == "2":
            et.view_expenses()
        elif ch == "3":
            et.total_expense()
        elif ch == "4":
            break
        else:
            print("Invalid Option!")


if __name__ == "__main__":
    main()
