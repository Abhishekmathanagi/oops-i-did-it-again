""""Create a Python class called BankAccount that represents a customer's bank account.

Every customer should have their own account holder name and account balance. They should be able to deposit money, withdraw money, and check their current balance.
2. Functional requirements
Requirement 1: Constructor (__init__)
- Accept the account holder's name.
- Accept the initial account balance.
- Store both values as instance variables.
Requirement 2: Deposit method
- Accept an amount from the user.
- Add that amount to the existing balance.
- Display the updated balance.
- Do not allow zero or negative deposits.
Requirement 3: Withdraw method
- Accept a withdrawal amount.
- Subtract it from the account balance.
- Do not allow withdrawal if the amount exceeds the available balance.
- Do not allow zero or negative withdrawals.
Requirement 4: Display method
Display:
- Account holder name.
- Current account balance."""

class Bank:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
        
    #depositmethosd
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print("amount is sucessfully")
            print(f"your {amount} is deposited")
            print(f"your account balance is{self.balance}")
        else:
            print("check your accoount man")
            

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")

        elif amount > self.balance:
            print("Insufficient balance!")
            print(f"Your current balance is ₹{self.balance}")

        else:
            self.balance -= amount
            print(f"₹{amount} successfully withdrawn")
            print(f"Your remaining balance is ₹{self.balance}")

account = Bank("Abhishek", 1000000)
account.withdraw(5000)