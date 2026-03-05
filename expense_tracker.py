import csv
import matplotlib.pyplot as plt
expenses = []
def load_from_file():
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["Amount"] = float(row["Amount"])
                expenses.append(row)
    except FileNotFoundError:
        pass
def save_to_file():
    with open("expenses.csv", "w", newline="") as file:
        fieldnames = ["Amount", "Category", "Date"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)
def add_expense():
    try:
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        date = input("Enter date (YYYY-MM-DD): ")
        expense = {
            "Amount": amount ,
            "Category": category ,
            "Date": date
        }
        expenses.append(expense)
        print("Expense added successfully!\n")
    except ValueError:
        print("Invalid amount! Please enter numbers only.\n")
def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return
    print("\nDate\t\tCategory\tAmount")
    for expense in expenses:
        print(f"{expense['Date']}\t{expense['Category']}\t\t{expense['Amount']}")
    print()
def generate_report():
    if not expenses:
        print("No data available.\n")
        return
    total_spent = sum(expense["Amount"] for expense in expenses)
    print(f"\nTotal Spending: {total_spent}")
    category_total = {}
    for expense in expenses:
        category = expense["Category"]
        category_total[category] = category_total.get(category, 0) + expense["Amount"]
    print("\nCategory-wise Spending:")
    for category, amount in category_total.items():
        print(f"{category}: {amount}")
    categories = list(category_total.keys())
    amounts = list(category_total.values())
    plt.bar(categories, amounts)
    plt.title("Expense Distribution")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
load_from_file()
while True:
    print("Personal Expense Tracker : ")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Generate Report")
    print("4. Save and Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        generate_report()
    elif choice == "4":
        save_to_file()
        print("Data saved successfully!")
        break
    else:
        print("Invalid choice!\n")