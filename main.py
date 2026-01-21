class BankAccount:

    #initialize account with pin & history
    def __init__(self, name, pin, balance=0):

        self.name = name
        self.pin = pin
        self.balance = balance
        self.history = []

        #deposit money
    def deposit(self,amount):
        self.balance += amount
        self.history.append(f"${amount} deposited! New balance: ${self.balance}")


    def withdraw(self,amount):
        if amount <=    self.balance:
            self.balance  -= amount
            self.history.append(f"Withdraw ${amount}")
            print(f"${amount} withdrawn! New balance: ${self.balance}")
        else:
            print("Not enough money")

    def show_balance(self):
        print(f"account holder: {self.name} balance: ${self.balance}")

    def show_history(self):
        print(self.history)




