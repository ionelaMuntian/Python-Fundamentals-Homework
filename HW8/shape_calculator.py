from abc import ABC, abstractmethod
import math

class Shape(ABC):
    """Abstract base class for geometric shapes."""

    @abstractmethod
    def area(self):
        """Calculate and return the area of the shape."""
        pass


class Rectangle(Shape):
    """Represents a rectangle with a given width and height.
    Area = width * height
    """
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    """Represents a circle with a given radius.
    Area = π * radius^2
    """
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)


# Print docstrings
print("Rectangle:", Rectangle.__doc__)
print("Circle:", Circle.__doc__)

# List of shape objects
shapes = [
    Rectangle(3, 4),
    Circle(5),
    Rectangle(2, 7),
    Circle(1.5)
]

# Print shape info
rectangles = 0
circles = 0
for shape in shapes:
    print(f"{type(shape).__name__} area: {shape.area():.2f}")
    if isinstance(shape, Rectangle):
        rectangles += 1
    elif isinstance(shape, Circle):
        circles += 1

print(f"\nTotal Rectangles: {rectangles}")
print(f"Total Circles: {circles}")
