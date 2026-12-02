"""Multilevel Inheritance is a type of inheritance in Python
in which a class inherits from another derived class, 
forming a chain of inheritance across multiple levels."""

#in-other words
"""A child class inherits from a parent class, and another 
child class inherits from that child class."""

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def show_person_details(self):
        print(self.name)
        print(self.age)
        
class Employee(Person):
    def __init__(self,name,age,emp_id,salary):
        self.name=name
        self.age=age
        self.emp_id=emp_id
        self.salary=salary
    
    def show_employee_details(self):
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
        
class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, team_size):
        super().__init__(name, age, emp_id, salary)#super() can be used to call the next class's implementation, but it is not compulsory for inheritance.
        self.team_size = team_size

    def show_manager_details(self):
        print("Team Size:", self.team_size)
        
mgr = Manager("Abhishek", 22, 101, 50000, 10)

mgr.show_person_details()
mgr.show_employee_details()
mgr.show_manager_details()