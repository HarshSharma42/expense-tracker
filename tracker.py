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

add_expense(250, "food", "lunch")
add_expense(1200, "travel", "bus ticket")
add_expense(80, "food", "tea and snacks")

show_expenses()
print("Total:", total_spent())