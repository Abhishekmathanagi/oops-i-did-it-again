"""The word polymorphism comes from two words:
- Poly = Many
- Morph = Forms
In Python OOP, polymorphism means one interface or 
method name can behave differently depending on the 
object using it."""

class Dog:
    def make_sound(self):
        print("woof")
 
class Cat:       
    def make_sound(self):
        print("meow")

class Parrot:
    def make_sound(self):
        print("sqack")
        
animals=[Dog(),Cat(),Parrot()]

for animal in animals:
    animal.make_sound()