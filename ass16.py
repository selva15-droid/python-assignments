class MaxValue:
    def find_max(self, a, b, c=None):
        if c is None:
            return max(a, b)
        else:
            return max(a, b, c)

# Usage
obj = MaxValue()
print(obj.find_max(10, 20))        # Two arguments
print(obj.find_max(10, 20, 30))    # Three arguments
class Shape:
    def area(self, a, b=None):
        if b is None:
            return a * a        # Square
        else:
            return a * b        # Rectangle

# Usage
s = Shape()
print(s.area(5))        # Square area
print(s.area(4, 6))     # Rectangle area
class Vehicle:
    def move(self):
        print("Vehicle moves on road")


class Car(Vehicle):
    def move(self):
        print("Car drives on road")
        super().move()


class ElectricCar(Car):
    def move(self):
        print("Electric car drives quietly on road")
        super().move()
# Calls Car.move(), which calls Vehicle.move()
# Usage
ec = ElectricCar()
ec.move()
class Shape:
    def draw(self):
        print("Drawing a shape")


class Circle(Shape):
    def draw(self):
        print("Drawing a circle")
        super().draw()


class ColoredCircle(Circle):
    def draw(self):
        print("Drawing a colored circle")
        super().draw()


# Usage
cc = ColoredCircle()
cc.draw()
