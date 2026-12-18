# Project: Expense Tracker - Installment 6
# Author: Danilo Ehmiel C. Esmeralda
# Description: Uses functions to manage and calculate expenses.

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
    print(f"Made by: {name} | Installment 6")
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


def add_expense(expenses):
    """Ask for an expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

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
                f"${expense['amount']}"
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
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if total > budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${budget - total} left.")
    else:
        print(f"  Within budget. ${budget - total} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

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