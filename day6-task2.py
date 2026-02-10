# Abstraction - Vehicle system 
# Create a program for a Vehicle System using Abstraction.
# Requirements
# 1. Create an abstract class Vehicle
#    abstract method: start_engine()
# 2. Create child class Car
#    implement start_engine()
# 3. Create child class Bike
#    implement start_engine()
# 4. Create child class Bus
#    implement start_engine()
# 5. Create objects and call start_engine() method.

from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass
    def brakes(self):
        print("brakes applied")

class car(vehicle):
    def start_engine(self):
        print("The car engine started")

class bike(vehicle):
    def start_engine(self):
        print("The bike engine started")

class bus(vehicle):
    def start_engine(self):
        print("The bus engine started")

c=car()
c.start_engine()
c.brakes()
b=bike()
b.start_engine()
B=bus()
B.start_engine()