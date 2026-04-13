# ==============================
# TOPIC: List Comprehension
# ==============================

# WHAT:
# Short way to create lists

# WHY:
# Cleaner and faster code

# HOW:
squares = [i*i for i in range(5)]
print(squares)

# REAL-WORLD:
# Process data list
prices = [100, 200, 300]
discounted = [p*0.9 for p in prices]
print(discounted)