# ==============================
# TOPIC: Class & Static Methods
# ==============================

# WHAT:
# @classmethod → works with class
# @staticmethod → utility function

# WHY:
# Better structure and organization

# HOW:
class Math:

    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def info(cls):
        print("This is Math class")

print(Math.add(2, 3))
Math.info()

# REAL-WORLD:
# Utility functions in large systems