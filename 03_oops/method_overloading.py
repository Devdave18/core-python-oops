# ==============================
# TOPIC: Method Overloading
# ==============================

# WHAT:
# Same method name with different number of arguments

# WHY:
# To make functions flexible

# HOW:
class Math:
    def add(self, a, b=0, c=0):
        return a + b + c

m = Math()
print(m.add(2, 3))       # 5
print(m.add(2, 3, 4))    # 9

# REAL-WORLD:
# Calculator that can add 2 or 3 numbers