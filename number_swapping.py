# Number Swapping Program (Ascending Order)

# Given values
x = 5
y = 9
z = 1

print("Before Swapping:")
print("x =", x)
print("y =", y)
print("z =", z)

# Swapping logic to arrange in ascending order
if x > y:
    x, y = y, x
if x > z:
    x, z = z, x
if y > z:
    y, z = z, y

print("\nAfter Swapping (Ascending Order):")
print("x =", x)
print("y =", y)
print("z =", z)