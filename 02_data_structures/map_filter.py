# ==============================
# TOPIC: Map & Filter
# ==============================

# WHAT:
# Functional programming tools

# WHY:
# Process data efficiently

# HOW:
nums = [1, 2, 3, 4]

# MAP
double = list(map(lambda x: x*2, nums))
print("Double:", double)

# FILTER
even = list(filter(lambda x: x % 2 == 0, nums))
print("Even:", even)

# REAL-WORLD:
# Data cleaning and transformation