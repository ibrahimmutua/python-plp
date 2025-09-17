class Animal:
    def move(self):
        raise NotImplementedError("Subclasses should implement this method!")


class Car(Animal):
    def move(self):
        print("Driving 🚗")


class Plane(Animal):
    def move(self):
        print("Flying ✈️")


class Fish(Animal):
    def move(self):
        print("Swimming 🐟")


class Dog(Animal):
    def move(self):
        print("Running 🐕")


# Creating instances of each class
vehicles_and_animals = [Car(), Plane(), Fish(), Dog()]

# Calling the move() method on each instance
for item in vehicles_and_animals:
    item.move()
