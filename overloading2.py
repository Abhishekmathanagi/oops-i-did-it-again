class Calculator:
    def add(self,*args):
        print(sum(args))
        
cal = Calculator()

cal.add(1,2)
cal.add(1,3,4)
cal.add(1,34,5,5,3,2,2)