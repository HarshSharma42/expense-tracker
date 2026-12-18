import csv

FILE_NAME = "expenses.csv"

def save_expenses():
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["amount", "category", "note"])
        for expense in expenses:
            writer.writerow([expense["amount"], expense["category"], expense["note"]])

expenses = []

def add_expense(amount, category, note):
    expense = {"amount": amount, "category": category, "note": note}
    expenses.append(expense)

def show_expenses():
    for expense in expenses:
        print(expense["amount"], expense["category"], expense["note"])

def total_spent():
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    return total

def total_by_category(category):
    total = 0
    for expense in expenses:
        if expense["category"] == category:
            total = total + expense["amount"]
    return total

def load_expenses():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                add_expense(int(row["amount"]), row["category"], row["note"])

    except FileNotFoundError:
        pass
    
def main():
    load_expenses()

    while True:
        print()
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Show totals")
        print("4. Quit")
        choice = input("Choose: ")

        if choice == "1":
            try:
                amount = int(input("Amount: "))
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue    
            except ValueError:
                print("Please enter a whole number.")
                continue
            category = input("Category: ").strip().lower()
            if category == "" or category.isdigit():
                print("Category must be a word, like food or travel.")
                continue
            note = input("Note: ").strip()
            add_expense(amount, category, note)
            save_expenses()
            print("Added.")
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            print("Total:", total_spent())
        elif choice == "4":
            print("Bye.")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")

main()