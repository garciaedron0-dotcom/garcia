class BankAccount_ebg:
    def __init__(self, account_name, balance):
        self.account_name = account_name
        self.balance = balance
    
    def deposit_ebg(self, amount):
        self.balance += amount
        print("Deposit successful")
    
    def withdraw_ebg(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
    
    def display_balance_ebg(self):
        print("Balance:", self.balance)

account_ebg = BankAccount_ebg("Juan", 5000)
account_ebg.deposit_ebg(1000)
account_ebg.withdraw_ebg(2000)
account_ebg.display_balance_ebg()
