"""Multiple Inheritance is a type of inheritance in Python where a single
child class inherits properties and methods from two or more parent classes."""

class Developer:
    def write_code(self):
        print("writing python code")
        
        
class Trainer:
    def teach(self):
        print("teaches python")
    
class TechnicalLead(Developer,Trainer):
    def manages_team(self):
        print("managing the techincal tema")
        
lead=TechnicalLead()
lead.write_code()
lead.teach()
lead.manages_team()