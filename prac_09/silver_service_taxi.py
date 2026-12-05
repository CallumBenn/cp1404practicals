"""
CP1404/CP5632 - Practical 09
Callum Bennett

Silver Service Taxi
"""
from prac_09.taxi import Taxi

class SilverServiceTaxi(Taxi):
    """Specialised version of a Taxi that includes a 'fanciness' rate and 'flagfall' charge."""
    flagfall = 4.50

    def __init__(self, name, fuel, fanciness=float):
        """Initialise a SilverServiceTaxi instance, based on parent class Taxi."""
        super().__init__(name, fuel)
        self.fanciness = fanciness
        self.price_per_km = Taxi.price_per_km * self.fanciness

    def __str__(self):
        """Return a string representation of a Taxi trip including flagfall charge."""
        return f"{super().__str__()}, {self.current_fare_distance}km on current fare, ${self.price_per_km:.2f}/km plus flagfall of ${self.flagfall:.2f}"


    def get_fare(self):
        """Return the price for the Taxi trip plus flagfall charge."""
        return (self.price_per_km * self.current_fare_distance) + self.flagfall

