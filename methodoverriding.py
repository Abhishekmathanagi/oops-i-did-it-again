"""Method overriding happens when a child class provides its own implementation of a method that already exists in its parent class.

In simple words:

The parent has a method. The child inherits it but decides to change how that method works."""

class Employee:
    def work(self):
        print("employee is working")
        
class Developer(Employee):
    def work(self):
        super().work()
        print("develpoer is writing code")
        
class Manager(Employee):
    def work(self):
        print("manager is managaing team")
        
        
emp=Employee()
dev=Developer()
man=Manager()

emp.work()
dev.work()
man.work()