# ==============================
# TOPIC: Constructor & Destructor
# ==============================

# WHAT:
# __init__ = constructor
# __del__ = destructor

# WHY:
# Initialize and clean resources

# HOW:
class Test:
    def __init__(self):
        print("Object created")

    def __del__(self):
        print("Object destroyed")

t = Test()

# REAL-WORLD:
# Opening & closing database connection