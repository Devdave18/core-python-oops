# ==============================
# TOPIC: Iterators
# ==============================

# WHAT:
# Object that can be iterated

# WHY:
# Traverse data step by step

# HOW:
nums = [1, 2, 3]
it = iter(nums)

print(next(it))
print(next(it))

# REAL-WORLD:
# Reading large datasets one by one