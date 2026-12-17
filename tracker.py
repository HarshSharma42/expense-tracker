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
    
load_expenses()

show_expenses()
print("Total:", total_spent())
print("Food:", total_by_category("food"))
print("Travel:", total_by_category("travel"))

save_expenses()