from abc import ABC,abstractmethod
class Employee(ABC):
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.__salary=salary
    
    def display_details(self):
        print(self.name)
        print(self.emp_id)
        print(self.__salary)
     
    @abstractmethod
    def calculate_salary(self):
        pass
    def get_salary(self):
        return self.__salary
    
class Developer(Employee):
    def __init__(self,name,emp_id,salary,programming_languaage):
        super().__init__(name, emp_id, salary)
        self.programming_language = programming_languaage
    
    def calculate_salary(self):
            return self.__salary
        
    def calculate_salary(self):
        return self.get_salary()
    
class Manager(Employee):
    def __init__(self,name,emp_id,salary,team_size):
        super().__init__(name,emp_id,salary)
        self.team_size = team_size
            
        
    def calculate_salary(self):
        return self.__salary
        
    def calculate_salary(self):
            return self.get_salary()
        
dev1 = Developer("Abhishek", "DEV101", 40000, "Python")
dev2 = Developer("Rahul", "DEV102", 50000, "JavaScript")

mgr1 = Manager("Priya", "MGR101", 60000, 5)

# Display employee details
dev1.display_details()
dev2.display_details()
mgr1.display_details()

# Calculate salaries
dev1.calculate_salary()
dev2.calculate_salary()
mgr1.calculate_salary()