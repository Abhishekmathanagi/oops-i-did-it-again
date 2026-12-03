from abc import ABC,abstractmethod

class Payment(ABC):
    def __init__(self,amount):
        self.amount=amount

    @abstractmethod
    def process_payment(self):
        print("processing payment")
    
    def  show_amount(self,amount):
        print(self.amount)
        
class UpiPayment(Payment):
    def process_payment(self):
        print("Processing UPI payment")
            
class CardPayment(Payment):
    def process_payment(self):
        print("Processing UPI payment")
            

upi1 = UpiPayment(1000)


card1 = CardPayment(2500)

upi2 = UpiPayment(500)


card2 = CardPayment(10000)