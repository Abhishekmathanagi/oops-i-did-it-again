from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @abstractmethod
    def work(self):
        pass

    def display_details(self):
        print(self.name)
        print(self.salary)


class Developer(Employee):

    def work(self):
        print("Developer writes code")


dev = Developer("Abhishek", 50000)

dev.display_details()
dev.work()