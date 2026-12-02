"""Hybrid inheritance is a type of inheritance that combines two
or more different types of inheritance (such as multiple, multilevel,
or hierarchical inheritance) within a single program."""

class Vehicle:
    def start(self):
        print("Vehicle started")


class Car(Vehicle):
    def drive(self):
        print("Driving on land")


class Boat(Vehicle):
    def sail(self):
        print("Sailing on water")


class AmphibiousVehicle(Car, Boat):
    def switch_mode(self):
        print("Switching between land and water")


av = AmphibiousVehicle()

av.start()
av.drive()
av.sail()
av.switch_mode()