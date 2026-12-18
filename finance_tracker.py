# Fixed transaction categories
CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")


class Transaction:
    def __init__(self, amount, category, transaction_type, date):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date


class BudgetManager:
    def __init__(self):
        self.transactions = []
        self.unique_categories = set()

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.unique_categories.add(transaction.category)

    def calculate_balance(self):
        income = 0
        expenses = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                income += transaction.amount
            elif transaction.transaction_type == "expense":
                expenses += transaction.amount

        return income - expenses

    def view_transactions(self):
        if not self.transactions:
            print("No transactions found.")
        else:
            for transaction in self.transactions:
                print(f"{transaction.date} | "
                      f"{transaction.category} | "
                      f"{transaction.transaction_type} | "
                      f"${transaction.amount:.2f}")

            print("Categories used:", ", ".join(sorted(self.unique_categories)))


manager = BudgetManager()

while True:
    print("\n===== Personal Finance Tracker =====")
    print("1. Add a transaction")
    print("2. View all transactions")
    print("3. View current balance")
    print("4. Convert balance to another currency")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        amount = float(input("Enter amount: $"))

        print("Available categories:", ", ".join(CATEGORIES))
        category = input("Enter category: ").strip().title()

        transaction_type = input("Income or expense: ").strip().lower()

        date = input("Enter date (YYYY-MM-DD): ").strip()

        transaction = Transaction(amount, category, transaction_type, date)
        manager.add_transaction(transaction)

        print("Transaction added successfully!")

    elif choice == "5":
        print("Thank you for using Personal Finance Tracker!")
        break