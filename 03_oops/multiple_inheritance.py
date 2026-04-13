# ==============================
# TOPIC: Multiple Inheritance
# ==============================

# WHAT:
# A class inherits from more than one class

# WHY:
# Combine features from multiple classes

# HOW:
class A:
    def show(self):
        print("Class A")

class B:
    def display(self):
        print("Class B")

class C(A, B):
    pass

c = C()
c.show()
c.display()

# REAL-WORLD:
# Person who is both Employee and Student