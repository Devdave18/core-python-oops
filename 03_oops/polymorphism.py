# ==============================
# TOPIC: Polymorphism
# ==============================

# WHAT:
# Same method, different behavior

# WHY:
# Flexibility in code

# HOW:
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

for animal in [Dog(), Cat()]:
    animal.sound()

# REAL-WORLD:
# Payment system (UPI, Card, Netbanking)