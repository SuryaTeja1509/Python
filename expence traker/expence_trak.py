from expence import Expense


def main():
    print("Running Expense Tracker!")
    expense_file_path = "expense.csv"

    # Get user input for expense
    expense = get_user_expense()
    print(expense)

    # Write expense to a file
    save_expense_to_file(expense, expense_file_path)

    # Read file and summarize expenses
    summarize_expense(expense_file_path)


def get_user_expense():
    print("Getting User Expense")
    expense_name = input("Enter the Name: ")
    expense_amount = float(input("Enter the amount: "))

    expense_categories = [
        "🍔 Food",
        "🏠 Home",
        "💼 Work",
        "🎉 Fun",
        "🧩 Misc",
    ]

    selected_index = -1  # default invalid value
    while True:
        print("Select a category: ")
        for i, category_name in enumerate(expense_categories):
            print(f"   {i+1}. {category_name}")

        value_range = f"[1 - {len(expense_categories)}]"
        try:
            selected_index = int(input(f"Enter the category number {value_range}: ")) - 1
        except ValueError:
            print("Please enter a valid number.")
            continue

        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = Expense(
                name=expense_name,
                category=selected_category,
                amount=expense_amount,
            )
            return new_expense
        else:
            print("Invalid category. Please try again!")


def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"Saving User Expense: {expense} to {expense_file_path}")
    with open(expense_file_path, "a", encoding="utf-8") as f:
        f.write(f"{expense.name},{expense.amount},{expense.category}\n")


def summarize_expense(expense_file_path):
    print("Summarizing Expenses...")

    expenses = {}
    with open(expense_file_path, "r", encoding="utf-8") as f:
        for line in f:
            name, amount, category = line.strip().split(",")
            amount = float(amount)
            expenses[category] = expenses.get(category, 0) + amount

    print("\nExpense Summary:")
    for category, total in expenses.items():
        print(f"  {category}: ₹{total:.2f}")


if __name__ == "__main__":
    main()
