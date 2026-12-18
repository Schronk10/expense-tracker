# Project: Expense Tracker - Installment 7
# Author: Danilo Ehmiel C. Esmeralda
# Description: Saves expenses and handles invalid user input.

def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Display the program footer."""
    print("-" * 40)
    print(f"Made by: {name} | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the message based on expense size."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load expenses from the CSV file."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = line.split(",")

                item = parts[0]
                amount = float(parts[1])
                category = parts[2]

                expense = {
                    "item": item,
                    "amount": amount,
                    "category": category
                }

                expenses.append(expense)

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )


def add_expense(expenses):
    """Ask for an expense, add it, and save the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    save_expenses(expenses)

    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Display all saved expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        for i, expense in enumerate(expenses, start=1):
            print(
                f"  {i}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    count = len(expenses)
    subtotal = 0

    for expense in expenses:
        subtotal = subtotal + expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${budget - total:.2f} left.")
    else:
        print(f"  Within budget. ${budget - total:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break

        else:
            print("  Please choose 1, 2, 3 or 4.")


main()