"""
CP1404/CP5632 - Practical 09
Callum Bennett

Silver Service Taxi Test
"""
from prac_09.silver_service_taxi import SilverServiceTaxi

"""For an 18 km trip in a SilverServiceTaxi with fanciness of 2, the fare should be $48.80 (rounded)"""
silver_service_taxi = SilverServiceTaxi("Hummer", 200, 2)
silver_service_taxi.drive(18)
assert silver_service_taxi.get_fare() == 48.80
print(silver_service_taxi)
"""For a 25 km trip in a SilverServiceTaxi with fanciness of 5, the fare should be $158.30 (rounded)"""
silver_service_taxi = SilverServiceTaxi("Jaguar", 200, 5)
silver_service_taxi.drive(25)
assert silver_service_taxi.get_fare() == 158.30
print(silver_service_taxi)