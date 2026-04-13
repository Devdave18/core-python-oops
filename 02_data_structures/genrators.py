# ==============================
# TOPIC: Generators
# ==============================

# WHAT:
# Function that yields values

# WHY:
# Memory efficient

# HOW:
def count():
    for i in range(3):
        yield i

for num in count():
    print(num)

# REAL-WORLD:
# Processing large files or AI datasets