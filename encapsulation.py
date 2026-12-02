#with out Encapsulation

class Bank:
    def __init__(self):
        self.balance=10000
        
    def show_balance(self):
        print(self.balance)
        
    def deposit(self,amount):
        self.balance+=amount
        
b=Bank()
b.deposit(1200)
b.show_balance()


