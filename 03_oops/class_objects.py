# ==============================
# TOPIC: Class & Object
# ==============================

# WHAT:
# Class = blueprint, Object = real instance

# WHY:
# Organize code and represent real-world entities

# HOW:
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name, "Age:", self.age)

# Object creation
s1 = Student("Dev", 22)
s1.display()

# REAL-WORLD:
# Student record system