
class Account:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited Rs. {amount}")
            print("Amount Deposited Successfully")
        else:
            print("Enter a valid amount")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                self.transactions.append(f"Withdrawn Rs. {amount}")
                print("Amount Withdrawn Successfully")
            else:
                print("Insufficient Balance")
        else:
            print("Enter a valid amount")

    # Transfer money
    def transfer(self, receiver, amount):
        if amount > 0:
            if amount <= self.balance:
                if self.acc_no != receiver.acc_no:
                    self.balance -= amount
                    receiver.balance += amount

                    self.transactions.append(
                        f"Transferred Rs. {amount} to Account {receiver.acc_no}"
                    )
                    receiver.transactions.append(
                        f"Received Rs. {amount} from Account {self.acc_no}"
                    )

                    print("Transfer Successful")
                else:
                    print("Cannot transfer to the same account")
            else:
                print("Insufficient Balance")
        else:
            print("Enter a valid amount")

    # Show Transactions
    def show_transactions(self):
        print("\n--------------Transaction History-----------")

        if self.transactions:
            for t in self.transactions:
                print(t)
        else:
            print("No transaction found")

        print("----------------------------------")

    # Display details
    def display(self):
        print(f"{self.acc_no}\t{self.name}\t{self.balance}")


class TransactionManagementSystem:
    def __init__(self):
        self.accounts = []

    # Find account
    def find_account(self, acc_no):
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                return acc
        return None

    # Create Account
    def create_account(self):
        acc_no = int(input("Enter account no: "))

        if self.find_account(acc_no):
            print("Account number already exists")
            return

        name = input("Enter account holder name: ")
        balance = float(input("Enter balance: "))

        if balance < 0:
            print("Balance cannot be negative")
            return

        acc = Account(acc_no, name, balance)
        self.accounts.append(acc)

        print("Account created successfully")

    # Deposit
    def deposit_money(self):
        acc_no = int(input("Enter account no: "))
        acc = self.find_account(acc_no)

        if acc:
            amount = float(input("Enter amount to deposit: "))
            acc.deposit(amount)
        else:
            print("Account not found")

    # Withdraw
    def withdraw_money(self):
        acc_no = int(input("Enter account no: "))
        acc = self.find_account(acc_no)

        if acc:
            amount = float(input("Enter amount to withdraw: "))
            acc.withdraw(amount)
        else:
            print("Account not found")

    # Transfer
    def transfer_money(self):
        sender_no = int(input("Enter sender account no: "))
        receiver_no = int(input("Enter receiver account no: "))

        sender = self.find_account(sender_no)
        receiver = self.find_account(receiver_no)

        if sender and receiver:
            amount = float(input("Enter transfer money: "))
            sender.transfer(receiver, amount)
        else:
            print("Invalid account number!")

    # Transaction History
    def transaction_history(self):
        acc_no = int(input("Enter account number: "))
        acc = self.find_account(acc_no)

        if acc:
            acc.show_transactions()
        else:
            print("Account not found")

    # Check Balance
    def check_balance(self):
        acc_no = int(input("Enter account no: "))
        acc = self.find_account(acc_no)

        if acc:
            print(f"Current Balance Rs. {acc.balance}")
        else:
            print("Account not found")

    # Display all accounts
    def display_All(self):
        print("\nAcc_no\tName\tBalance")
        print("-----------------")

        if self.accounts:
            for acc in self.accounts:
                acc.display()
        else:
            print("No accounts available")


# ----------- Main Program -------------

system = TransactionManagementSystem()

while True:
    print("\n===== Transaction Management System =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. View Transaction History")
    print("6. Check Balance")
    print("7. Display All Accounts")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        system.create_account()

    elif choice == 2:
        system.deposit_money()

    elif choice == 3:
        system.withdraw_money()

    elif choice == 4:
        system.transfer_money()

    elif choice == 5:
        system.transaction_history()

    elif choice == 6:
        system.check_balance()

    elif choice == 7:
        system.display_All()

    elif choice == 8:
        print("System closed!")
        break

    else:
        print("Invalid choice!")


             

