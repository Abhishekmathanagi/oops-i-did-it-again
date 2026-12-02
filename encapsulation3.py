"""Challenge: Student Marks Management System
Problem statement:

Create a Python class called Student that manages student information while protecting their marks from direct access.
Requirements
1. Create a class named Student.
2. Create a constructor (__init__).
3. Accept the following details:
   - Student name
   - Roll number
   - Marks
4. Make marks a private variable.
5. Create a method get_marks() to display the marks.
6. Create a method update_marks() to update marks.
7. Do not allow marks below 0 or above 100.
8. Create two student objects with different details."""

class Student:
    def __init__(self,student_name,rollno,marks):
        self.student_name=student_name
        self.rollno=rollno
        self.__marks=marks
        
    
    def get_marks(self):
        print(self.__marks)
        
    def update_marks(self, new_marks):
        if 0<=new_marks<=100:
            self.__marks=new_marks
            print(self.__marks)
        else:
            print('enter a valid marks') 
            
s1 = Student("Abhishek", 101, 85)
s1.get_marks()
s1.update_marks(919)