class Upi:
    def pay(self,amount):
        print(f"paid {amount} using upi")
        
class CreditCard:
    def pay(self,amount):
        print(f"paid{amount} using creditcard")
    
class Paypal:
    def pay(self,amount):
        print(f"paid{amount} using paypal")
        
def process_payment(payment_method,amount):
    payment_method.pay(amount)
        
upi=Upi()
creditcard=CreditCard()
paypal=Paypal()

process_payment(upi,12134)
process_payment(creditcard,2000)
process_payment(paypal,3200)