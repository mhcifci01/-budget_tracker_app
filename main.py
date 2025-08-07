import csv
import matplotlib.pyplot as plt

def add_transaction(transactions, amount, category, type_):
    transactions.append({
        'amount': amount,
        'category': category,
        'type': type_
    })

def save_to_csv(transactions, filename="transactions.csv"):
    with open(filename, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["amount", "category", "type"])
        writer.writeheader()
        writer.writerows(transactions)
    print(f"Data saved to {filename}")

def visualize(transactions):
    income = sum(t['amount'] for t in transactions if t['type'] == 'income')
    expense = sum(t['amount'] for t in transactions if t['type'] == 'expense')

    plt.bar(["Income", "Expense"], [income, expense], color=['green', 'red'])
    plt.title("Monthly Budget Analysis")
    plt.ylabel("Amount")
    plt.show()

def main():
    transactions = []
    while True:
        action = input("Add transaction (a), Save (s), Visualize (v), Quit (q): ").lower()
        if action == 'a':
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            type_ = input("Type (income/expense): ").lower()
            add_transaction(transactions, amount, category, type_)
        elif action == 's':
            save_to_csv(transactions)
        elif action == 'v':
            visualize(transactions)
        elif action == 'q':
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()