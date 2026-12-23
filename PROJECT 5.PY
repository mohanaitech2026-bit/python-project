class Car:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def display(self):
        print(self.brand, "car is starting")
        print(self.brand, "car is stopping")


car1 = Car("BMW", "Black")

print(car1.brand)
print(car1.color)

car1.display()
