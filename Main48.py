# Abstract classes

# Prevents a user from creating an object of that class
# & Compels a user to override abstract methods in a child class

# Abstract Class = A class that contains one or more abstract methods
# Abstract Method = a method that has a declaration but does not have an implementation

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def go(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):

    def go(self):
        print("You drive the car")

    def stop(self):
        print("You stop the car")

class Motorcycle(Vehicle):

    def go(self):
        print("You drive the motorcycle")

    def stop(self):
        print("You stop the motorcycle")

# vehicle = Vehicle() - can no longer be created
car = Car()
motorcycle = Motorcycle()

# vehicle.go() - now prevented
car.go()
motorcycle.go()

car.stop()
motorcycle.stop()