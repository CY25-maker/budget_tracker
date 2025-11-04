import csv
from datetime import datetime

# File where transactions will be stored
FILE_PATH = "data/transactions.csv"

# Simple auto-categorization rules
CATEGORY_KEYWORDS = {
    "food": ["grocery", "restaurant", "coffee", "food"],
    "transport": ["uber", "bus", "train", "gas"],
    "entertainment": ["movie", "game", "netflix"],
    "utilities": ["electric", "water", "internet"],
}

def categorize(description):
    desc = description.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(word in desc for word in keywords):
            return category
    return "other"

def add_transaction():
    description = input("Description: ")
    amount = float(input("Amount (positive = income, negative = expense): "))
    category = categorize(description)
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_PATH, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, description, amount, category])

    print(f"Added: {description} - ${amount} ({category})")

def main_menu():
    while True:
        print("\n--- Budget Tracker ---")
        print("1. Add income/expense")
        print("2. Exit")
        
        choice = input("Choose an option: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()