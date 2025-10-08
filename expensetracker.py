# Simple Expense Tracker

expenses = []

def add_expense():
    try:
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category (food, transport, etc.): ")
        expenses.append({"name": name, "amount": amount, "category": category})
        print("Expense added!\n")
    except ValueError:
        print("Please enter a valid number for amount.\n")

def view_expenses():
    if not expenses:
       print("No expenses yet.\n")
       return
    total = 0
    print("\nAll Expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(str(i) + ". " + exp['name'] + " - $" + str(exp['amount']) + " (" + exp['category'] + ")")
        total += exp['amount']
    print("\nTotal Expenses: $" + str(total) + "\n")

def main():
    print("=== Welcome to Expense Tracker ===\n")
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()