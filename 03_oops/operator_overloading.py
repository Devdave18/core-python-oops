# ==============================
# TOPIC: Operator Overloading
# ==============================

# WHAT:
# Custom behavior for operators (+, -, etc.)

# WHY:
# Make objects behave like built-in types

# HOW:
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

n1 = Number(5)
n2 = Number(3)

print(n1 + n2)

# REAL-WORLD:
# Custom math objects in scientific computing