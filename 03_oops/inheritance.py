# ==============================
# TOPIC: Inheritance
# ==============================

# WHAT:
# One class inherits another

# WHY:
# Code reuse

# HOW:
class Person:
    def speak(self):
        print("Speaking")

class Student(Person):
    def study(self):
        print("Studying")

s = Student()
s.speak()
s.study()

# REAL-WORLD:
# Person → Student → Teacher