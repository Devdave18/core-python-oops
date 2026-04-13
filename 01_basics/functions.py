# ==============================
# TOPIC: Functions
# ==============================

# WHAT:
# A reusable block of code.

# WHY:
# Avoid repetition, improve readability.

# HOW:
def add(a, b):
    return a + b

result = add(5, 3)
print("Sum:", result)

# REAL-WORLD EXAMPLE:
# Calculate total price
def calculate_total(price, tax):
    return price + tax

print("Total:", calculate_total(100, 18))