import os
filename = "expenses.txt"
#Load Expensese from file 
def load_expenses():
    expenses = []
    if os.path.exists(filename):
        with open(filename,"r") as file:
            for line in file:
                item,amount = line.strip().split(",")
                expenses.append([item,float(amount)])
    return expenses

#Save expenses to file 
def save_expenses(expenses):
    with open(filename,"w") as file:
        for item,amount in expenses:
            file.write(f"{item},{amount}\n")

#Display all expenses
def show_expenses(expenses):
    if not expenses:
        print("No expense found!")
    else:
        print("\n-----Your Expenses-----")
        for i, (item,amount) in enumerate(expenses,1):
            print(f"{i}.{item}:₹{amount}")
            print(f"Total Expenses :₹{sum(amount for _,amount in expenses)}")

#Main programm
expenses = load_expenses()
while True:
    print("\n-----Expense Tracker Menu-----")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Total Expense")
    print("4. Exit")
    choice = (input("Enter your choice(1-4): "))
    if choice == "1":
        item = input("Enter Expensive item: ")
        amount = float(input("Enter amount (₹): "))
        expenses.append([item,amount])
        save_expenses(expenses)
        print("Expenses Added Successfully ")
    elif choice =="2":
        show_expenses(expenses)
    elif choice == "3":
        total = sum(amount for _, amount in expenses)
    elif choice == "4":
        print("Data saved. Exiting...")
        break
    else:
        print("Invalid Choice! Please enter 1-4.")
