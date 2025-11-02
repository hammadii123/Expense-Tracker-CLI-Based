import json 
import os
FILE_NAME = "expenses.json"


# print(os.path)
def loadExpenses():
    if os.path.exists(FILE_NAME):
        with open (FILE_NAME,'r') as file:
            return json.load(file)
    else:
        return []
    
def saveExpenses(expenses):
    with open (FILE_NAME,"w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    name=input("Enter the expense name:")
    amount=float(input("Enter the expense amount:"))
    expenses=loadExpenses()
    expenses.append({"name": name, "amount": amount})
    saveExpenses(expenses)
    print(f"{name} added successfully with the amount: {amount}")


def show_expenses():
    expenses=loadExpenses()

    if not expenses:
        print("No expenses were found..")
        return 
    
    total=0
    print("****List of expenses****")
    for number,expense in enumerate(expenses):
         print(f"{number}. {expense['name']} - Rs {expense['amount']}")
         total += expense["amount"]

    print(f"\n💰 Total Expense: Rs {total}")

def delete_expense():
    expenses = loadExpenses()
    show_expenses()

    if not expenses:
        return

    index = int(input("\nWhich expense do you wanna delete? (Enter number): "))
    if 1 <= index <= len(expenses):
        removed = expenses.pop(index - 1)
        saveExpenses(expenses)
        print(f"🗑 '{removed['name']}' is deleted successfully!")
    else:
        print("Invalid number.")



def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. Show Expenses")
        print("3. Delete Expense")
        print("4. Exit")

        choice = input("Choose option (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            print("👋 Goodbye!")
            break
        else:
            print(" Invalid choice, try again.")

if __name__ == "__main__":
    main()


# add_expense()