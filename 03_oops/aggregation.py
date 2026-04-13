# ==============================
# TOPIC: Aggregation
# ==============================

# WHAT:
# Weak relationship between objects

# WHY:
# Objects can exist independently

# HOW:
class Student:
    def __init__(self, name):
        self.name = name

class College:
    def __init__(self, student):
        self.student = student

s = Student("Dev")
c = College(s)

print(c.student.name)

# REAL-WORLD:
# Student can exist without college