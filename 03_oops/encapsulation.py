# ==============================
# TOPIC: Encapsulation
# ==============================

# WHAT:
# Hiding data using private variables

# WHY:
# Protect data from direct access

# HOW:
class Bank:
    def __init__(self):
        self.__balance = 1000   # private

    def get_balance(self):
        return self.__balance

b = Bank()
print(b.get_balance())

# REAL-WORLD:
# ATM system (balance hidden)