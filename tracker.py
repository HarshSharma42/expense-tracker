def add_expense(amount, category, note):
    return {"amount": amount, "category": category, "note": note}

expense = add_expense(250, "food", "lunch")
print(expense)