# ==============================
# TOPIC: Abstraction
# ==============================

# WHAT:
# Hide implementation, show only functionality

# WHY:
# Reduce complexity

# HOW:
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def area(self):
        return 3.14 * 5 * 5

c = Circle()
print(c.area())

# REAL-WORLD:
# Car driving (user doesn't know engine details)