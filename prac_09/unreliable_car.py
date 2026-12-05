"""
CP1404/CP5632 - Practical 09
Callum Bennett

Unreliable Car
"""
from prac_09.car import Car
import random

class UnreliableCar(Car):
    """Specialised version of a Car with a reliability attribute determining the likelihood the car will drive."""

    def __init__(self, reliability=float, name="", fuel=0):
        """Initialise a UnreliableCar instance, based on parent class Car."""
        super().__init__(name, fuel)
        self.reliability = reliability

    # def __str__(self):
    #     """Return a string representation """

    def drive(self, distance):
        """Drive the car if a randomly generated number from 1-100 is less than reliability"""
        if random.randint(0, 100) < int(self.reliability):
            distance_driven = super().drive(distance)
            return distance_driven
