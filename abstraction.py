"Abstraction is the process of hiding implementation details and showing only the essential features to the user. example:withdrawing cash from ATM"

from abc import ABC,abstractmethod
class BankApp(ABC):
    
    def database(self):
        print("connected to database")
    
    @abstractmethod    
    def security(self):
        pass
    
class MobileAPP(BankApp):
    
    def mobile_login(self):
        print('login into mobile')
        
    def security(self):
        print("mobile security")  
        
        
mob=MobileAPP()