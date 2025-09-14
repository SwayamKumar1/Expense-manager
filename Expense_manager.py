import json
from datetime import datetime

class Expense():
    def __init__(self, amount, category, description, date):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date
    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
        }
expenses = []

def load_expenses():
    """Load expenses from expenses.json if it exists"""
    global expenses
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []

def save_expenses():
    """Save expenses to expenses.json"""
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expense):
    expenses.append(expense.to_dict())
    return "Expense added successfully."

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
    else:
        print("\n--- Your Expenses ---")
        for i, expense in enumerate(expenses, 1):
            print(f"{i}. ${expense['amount']} - {expense['category']} - {expense['description']} on {expense['date']}")

def delete_expense(index):
    try:
        removed = expenses.pop(index - 1)
        save_expenses()
        return f"Removed expense: ${removed['amount']} - {removed['category']} - {removed['description']} on {removed['date']}"
    except (IndexError, ValueError):
        return "Invalid expense number."

def search_by_category(category):
    results = [exp for exp in expenses if exp['category'].lower() == category.lower()]
    if not results:
        print("No expenses found in this category.")
    else:
        for i, exp in enumerate(results, 1):
            print(f"{i}. ${exp['amount']} - {exp['category']} - {exp['description']} on {exp['date']}")
        
def main():
    load_expenses()
    while True:
        print("\n--- Expense Manager Menu ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Search by Category")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")
        
        if choice == '1':
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                description = input("Enter description: ")
                date = input("Enter date (YYYY-MM-DD) or leave blank for today: ")
                if not date:
                    date = datetime.now().strftime("%Y-%m-%d")
                new_expense = Expense(amount, category, description, date)
                print(add_expense(new_expense))
                save_expenses()
            except ValueError:
                print("Invalid input. Please enter correct values.")
        
        elif choice == '2':
             view_expenses()
        
        elif choice == '3':
            try:
                index = int(input("Enter the expense number to delete: "))
                print(delete_expense(index))
            except ValueError:
                print("Please enter a valid number.")
        
        elif choice == '4':
            category = input("Enter category to search: ")
            search_by_category(category)
        
        elif choice == '5':
            save_expenses()
            print("Exiting the program. Goodbye!")
            break
        
        else:
            print("Invalid choice, please try again!")
        
if __name__ == "__main__":
     main()
