class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def __eq__(self, other):
        return self.area() == other.area()

r1 = Rectangle(4, 6) # area 24
r2 = Rectangle(3, 8) # area 24
r3 = Rectangle(5, 5) # area 25

print("r1 == r2:", r1 == r2) # True
print("r1 == r3:", r1 == r3) # False