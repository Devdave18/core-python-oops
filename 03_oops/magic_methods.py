# ==============================
# TOPIC: Magic Methods (Dunder)
# ==============================

# WHAT:
# Special methods like __str__

# WHY:
# Customize object behavior

# HOW:
class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Person name is {self.name}"

p = Person("Dev")
print(p)

# REAL-WORLD:
# Custom object printing/logging