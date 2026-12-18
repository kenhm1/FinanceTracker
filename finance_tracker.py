# Import necessary libraries
import math 
from datetime import datetime

import requests
# Fixed transaction categories
CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")

# Transaction class to represent individual transactions
class Transaction:
    def __init__(self, amount, category, transaction_type, date):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date

# Budget management class
class BudgetManager:
    def __init__(self):
        self.transactions = []
        self.unique_categories = set()
# Adds a new transaction to the list and updates unique categories
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.unique_categories.add(transaction.category)
# Calculates the difference between income and expenses
    def calculate_balance(self):
        income = 0
        expenses = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                income += transaction.amount
            elif transaction.transaction_type == "expense":
                expenses += transaction.amount

        return income - expenses
# Displays all transactions and the unique categories used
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
    # Retrieves exchange rate data from a public API
    def get_exchange_rates(self):
        url = "https://open.er-api.com/v6/latest/USD"

        try:
 # Send a request to the API
            response = requests.get(url, timeout=10)

 # Check for HTTP errors
            response.raise_for_status()

 # Convert the JSON response into a dictionary
            data = response.json()

# Check if the API request was successful
            if isinstance(data, dict) and data.get("result") == "success":
                if isinstance(data.get("rates"), dict):
                    return data

            print("Unable to retrieve exchange rates.")
            return None

 # Handle connection and API errors
        except requests.exceptions.RequestException:
            print("Unable to connect to the API.")
            return None 


manager = BudgetManager()
# main menu loop
while True:
    print("\n===== Personal Finance Tracker =====")
    print("1. Add a transaction")
    print("2. View all transactions")
    print("3. View current balance")
    print("4. Convert balance to another currency")
    print("5. Exit")

# display menu and get user choice
    choice = input("Enter your choice: ").strip()

# add a new transaction
    if choice == "1":
        try:
            # Get the transaction details from the user
            amount = float(input("Enter amount: $"))
            # Make sure the amount is positive and finite
            if amount <= 0 or not math.isfinite(amount):
                print("Please enter a valid positive amount.")
                continue

# Print available categories and get the category from the user
            print("Available categories:", ", ".join(CATEGORIES))
            category = input("Enter category: ").strip().title()

            if category not in CATEGORIES:
                print("Invalid category.")
                continue

# Ask if the transaction is an income or expense
            transaction_type = input("Income or expense: ").strip().lower()

            if transaction_type not in ("income", "expense"):
                print("Invalid transaction type.")
                continue
            # Get the transaction date
            date = input("Enter date (YYYY-MM-DD): ").strip()

            # Check if the date is valid
            try:
                valid_date = datetime.strptime(date, "%Y-%m-%d")

                if valid_date.strftime("%Y-%m-%d") != date:
                    raise ValueError

            except ValueError:
                print("Invalid date. Please use YYYY-MM-DD.")
                continue

# Create and store the transaction in the budget manager
            transaction = Transaction(amount, category, transaction_type, date)
            manager.add_transaction(transaction)

            print("Transaction added successfully!")
# Handle invalid amount input
        except ValueError:
            print("Invalid amount. Please enter a number.")

    elif choice == "2":
        manager.view_transactions()

# Calculate and display the current balance
    elif choice == "3":
        print(f"Current balance: ${manager.calculate_balance():.2f}")

# Convert the current balance into another currency
    elif choice == "4":
        data = manager.get_exchange_rates()

# Return to the menu if the API request fails
        if data is None:
            continue

# Extract exchange rates from the dictionary
        rates = data["rates"]

# Ask the user which currency they want
        currency = input("Enter currency code (EUR, MXN, GBP, JPY): ").strip().upper()

        # Check if the currency is valid
        if currency in rates:
            balance = manager.calculate_balance()
            exchange_rate = rates[currency]

# Calculate the converted balance
            converted_balance = balance * exchange_rate

# Display the conversion results
            print(f"Current balance: ${balance:.2f}")
            print(f"Exchange rate: {exchange_rate}")
            print(f"Converted balance: {converted_balance:.2f} {currency}")

        else:
            print("Invalid currency code.")
# Exit the program
    elif choice == "5":
        print("Thank you for using Personal Finance Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")