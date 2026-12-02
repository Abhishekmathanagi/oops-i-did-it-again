class Developer:
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
        
    def display(self):
        print(self.name)
        print(self.emp_id)
        print(self.salary)
        
    def write_code(self):
        print("develpoer writes the code")
        

class Manager:
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
    
    def display(self):
            print(self.name)
            print(self.emp_id)
            print(self.salary)
            
    def manage_team(self):
        print("manager is managing the team")    
        
"""We are repeating the same constructor and display method in both classes.

If we have 10 employee types, we'll repeat a lot of code.

This is where inheritance helps us."""