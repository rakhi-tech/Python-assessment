class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} Deposited Successfully")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} Withdrawn Successfully")
        else:
            print("Insufficient Balance")

    def display(self):
        print("\n----- Account Details -----")
        print("Account No :", self.acc_no)
        print("Name       :", self.name)
        print("Balance    : ₹", self.balance)


accounts = []

while True:
    print("\n====== BANK MANAGEMENT SYSTEM ======")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Display Account")
    print("5. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        acc_no = int(input("Enter Account Number: "))
        name = input("Enter Name: ")
        balance = float(input("Enter Initial Balance: "))
        accounts.append(BankAccount(acc_no, name, balance))
        print("Account Created Successfully!")

    elif choice == 2:
        acc = int(input("Enter Account Number: "))
        for a in accounts:
            if a.acc_no == acc:
                amt = float(input("Enter Amount: "))
                a.deposit(amt)
                break
        else:
            print("Account Not Found")

    elif choice == 3:
        acc = int(input("Enter Account Number: "))
        for a in accounts:
            if a.acc_no == acc:
                amt = float(input("Enter Amount: "))
                a.withdraw(amt)
                break
        else:
            print("Account Not Found")

    elif choice == 4:
        acc = int(input("Enter Account Number: "))
        for a in accounts:
            if a.acc_no == acc:
                a.display()
                break
        else:
            print("Account Not Found")

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
