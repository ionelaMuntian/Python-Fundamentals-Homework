x = 100
y = -30
z = 0

# Conversions
print(f"int to float: {float(x)}")
print(f"int to bool: {bool(x)}")  # True
print(f"z to bool: {bool(z)}")    # False

# Identity checks
a = 100
b = int("100")
print(f"x == a: {x == a}, x is a: {x is a}")  # Usually True
print(f"x == b: {x == b}, x is b: {x is b}")  # `is` might be False
