# ==============================
# TOPIC: Duck Typing
# ==============================

# WHAT:
# Object type doesn't matter, behavior matters

# WHY:
# Flexibility in Python

# HOW:
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())

# REAL-WORLD:
# Different devices with same interface (USB devices)