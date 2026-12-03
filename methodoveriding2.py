class Employee:
    def calculate_salary(self):
        print("calculating basci employee salary")

class Developer(Employee):
    def calculate_salary(self):
        super().calculate_salary()
        print("Calcuateing developer salary with bonus")
        
class Managaer(Employee):
    def calculate_salary(self):
        print("Calculating manager salary with incentives")
        
        
emp=Employee()
dev=Developer()
Man=Managaer()

emp.calculate_salary()
dev.calculate_salary()
Man.calculate_salary()