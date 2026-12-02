#__init__ is a spical method (constructor)
#__init__ runs automatically when an object is created

#self stores data inside object

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def info(self):
        print(self.name)
        print(self.age)
        
stud1=Student('abhishek',22)
stud1.info()