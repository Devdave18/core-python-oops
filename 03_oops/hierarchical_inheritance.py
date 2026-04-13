# ==============================
# TOPIC: Hierarchical Inheritance
# ==============================

# WHAT:
# One parent, multiple child classes

# WHY:
# Share common functionality

# HOW:
class Parent:
    def common(self):
        print("Common feature")

class Child1(Parent):
    pass

class Child2(Parent):
    pass

c1 = Child1()
c2 = Child2()

c1.common()
c2.common()

# REAL-WORLD:
# One system used by multiple departments