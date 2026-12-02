"""Encapsulation:

"Encapsulation is the process of protecting data inside a class. 
It allows controlled access to data through class methods rather 
than allowing unrestricted direct access. 
It helps keep data safe, controlled, and secure."
Remember these 3 points:
1. Data Protection – Restricts direct access to data.
2. Controlled Access – Uses methods to access and modify data.
3. Data + Methods – Combines variables and methods inside a class."""

#with out Encapsulation
#"__" will make variable private so we can change or alter the value of that corresponding instance

class Bank:
    def __init__(self):
        self.__balance=10000
        
    def show_balance(self):
        print(self.__balance)
        
    def deposit(self,amount):
        self.balance+=amount
        
b=Bank()
b.__balance=0
b.show_balance()


