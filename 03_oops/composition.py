# ==============================
# TOPIC: Composition
# ==============================

# WHAT:
# One class contains another class object (HAS-A relationship)

# WHY:
# Better design than inheritance (flexible & modular)

# HOW:
class Engine:
    def start(self):
        print("Engine started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def drive(self):
        self.engine.start()
        print("Car is moving")

c = Car()
c.drive()

# REAL-WORLD:
# Car HAS an Engine