
from abc import ABC, abstractmethod


# Abstract Parent Class
class Vehicle(ABC):

    def __init__(self, vehicle_number):
        self.vehicle_number = vehicle_number

    @abstractmethod
    def calculate_fare(self, distance):
        pass


# Child Class
class Bike(Vehicle):

    def calculate_fare(self, distance):
        return 20 + (distance * 8)


# Child Class
class Auto(Vehicle):

    def calculate_fare(self, distance):
        return 20 + (distance * 15)
