def delete_expense():
    if not expense:
        print("No expenses to delete.")
        return
    for number, expense in enumerate(expense, start=1):
        print(f"{number}. {expense['description']}")
    choice = input("Expense number to delete: ")
    if not choice.isdigit():
        print("Invalid expense number.")
        return
    index = int(choice) - 1
    if 0 <= index < len(expense):
        removed = expense.pop(index)
        print(f"Deleted: {removed['description']}")  # on confirme la suppression
    else:
        print("Invalid expense number.")


def show_average():
    if not expense:
        print("No expenses recorded.")
        return
    total = sum(item["amount"] for item in expense)
    average = total / len(expense)
    print(f"Average expense: {average:.2f}")