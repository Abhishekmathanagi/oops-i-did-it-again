"Method overloading means defining multiple methods with the same name but different parameters to perform different operations."

class Calculator:
    def add(self,*numbers):
        print(sum(numbers))
        
        
cal=Calculator()
cal.add(10,20)
cal.add(10,20,21)