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


# Testing the program
manager = BudgetManager()

transaction1 = Transaction(500, "Freelance", "income", "2026-12-08")
transaction2 = Transaction(50, "Food", "expense", "2026-12-08")

manager.add_transaction(transaction1)
manager.add_transaction(transaction2)

print(manager.calculate_balance())
manager.view_transactions()