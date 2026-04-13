# ==============================
# TOPIC: Multilevel Inheritance
# ==============================

# WHAT:
# Chain of inheritance

# WHY:
# Step-by-step feature extension

# HOW:
class A:
    def method_a(self):
        print("A")

class B(A):
    def method_b(self):
        print("B")

class C(B):
    def method_c(self):
        print("C")

c = C()
c.method_a()
c.method_b()
c.method_c()

# REAL-WORLD:
# Grandparent → Parent → Child