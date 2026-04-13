# ==============================
# TOPIC: Method Overriding
# ==============================

# WHAT:
# Child class modifies parent method

# WHY:
# To provide specific behavior

# HOW:
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

d = Dog()
d.sound()

# REAL-WORLD:
# Payment system (different payment types behave differently)