class Employee:#parent classs method
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
        
    def display(self):
        print(self.name)
        print(self.emp_id)
        print(self.salary)
        
class Developer(Employee):# child class method
    def work(self):
        print("develpoer writes code")
        
        
class Manager(Employee):# child class method
    def mngwork(self):
        print("manager only conducts meeting stuff not coding")


#we can acess the both the child class from parent class in other word 
#here we are taking/inherting properties  from parent class to child classes
#which make code reuseable ,comman method in parents,easier mainaince ,better 
# class structure

dev = Developer("Abhishek", 101, 30000)
dev.display()
dev.work()

print("--------------------------")
mnr=Manager("swapna",102,2000)
mnr.display()
mnr.mngwork()