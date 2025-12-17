# Class Variables - Some Attribute shared across each object in the class

from car import Car

car_1 = Car("Porsche", "911 GT3RS", 2023, "Black")
car_2 = Car("Lamborghini", "Aventador", 2012, "Yellow")

# car_1.wheels = 2       # you can still change an objects' attributes individually

# Car.wheels = 2           # you can still change the entire classes attributes which will change for every object in the class

print(car_1.wheels)
print(car_2.wheels)

# print(Car.wheels)