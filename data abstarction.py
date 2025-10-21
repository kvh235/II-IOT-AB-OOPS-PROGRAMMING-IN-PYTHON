from abc import ABC, abstractmethod

# Abstract Base Class
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

    def description(self):
        return "This is a vehicle."

# Concrete Subclass 1
class Car(Vehicle):
    def start_engine(self):
        return "Car engine started."

    def stop_engine(self):
        return "Car engine stopped."

# Concrete Subclass 2
class Bike(Vehicle):
    def start_engine(self):
        return "Bike engine started."

    def stop_engine(self):
        return "Bike engine stopped."

# Using the classes
car = Car()
bike = Bike()

print(car.description())  # Output: This is a vehicle.
print(car.start_engine())  # Output: Car engine started.
print(car.stop_engine())   # Output: Car engine stopped.

print(bike.description())  # Output: This is a vehicle.
print(bike.start_engine())  # Output: Bike engine started.
print(bike.stop_engine())   # Output: Bike engine stopped.
