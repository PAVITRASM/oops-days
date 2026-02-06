# Hierarchical inheritance
# Parent Class
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.balance)


# Child Class 1: SavingsAccount
class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print("Interest added:", interest)


# Child Class 2: CurrentAccount
class CurrentAccount(BankAccount):
    def __init__(self, account_holder, balance, overdraft_limit):
        super().__init__(account_holder, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw_with_overdraft(self, amount):
        if amount <= self.balance + self.overdraft_limit:
            self.balance -= amount
            print("Withdrawn with overdraft:", amount)
        else:
            print("Overdraft limit exceeded")


# Creating objects and testing methods

print("---- Savings Account ----")
savings = SavingsAccount("Pavitra", 10000, 5)
savings.display_balance()
savings.deposit(2000)
savings.add_interest()
savings.withdraw(3000)
savings.display_balance()

print("\n---- Current Account ----")
current = CurrentAccount("Rahul", 5000, 3000)
current.display_balance()
current.deposit(1000)
current.withdraw_with_overdraft(8000)
current.display_balance()
