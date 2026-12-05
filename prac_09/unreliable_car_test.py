"""
CP1404/CP5632 - Practical 09
Callum Bennett

Unreliable Car Test
"""
from prac_09.unreliable_car import UnreliableCar

print("100% likelihood:")
unreliable_car = UnreliableCar(101, "Corolla", 100)
for i in range(0, 5):
    unreliable_car.drive(20)
    print(unreliable_car)
print("50% likelihood:")
unreliable_car = UnreliableCar(50, "Corolla", 100)
for i in range(0, 5):
    unreliable_car.drive(20)
    print(unreliable_car)
print("5% likelihood:")
unreliable_car = UnreliableCar(5, "Corolla", 100)
for i in range(0, 5):
    unreliable_car.drive(20)
    print(unreliable_car)
