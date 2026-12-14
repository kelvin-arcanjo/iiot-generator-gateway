# int(x)
# float(x)
# bool(x)
# str(x)

x = 2
y = 3.5

print("x:", x)
print("type(x):", type(x))

print("y:", y)
print("type(y):", type(y))

z = x + y
print("z:", z)
print("type(z):", type(z))

k = int(y) # convert float to integer
print("k:", k)
print("type(k):", type(k))

b = "2.45"
print("type(b):", type(b))

a = float(b) # convert string to float
print("a:", a)
print("type(a):", type(a))

xs="5.25"
print("type(xs):", type(xs))

xs_plus = int(float(xs)) + 1
print("xs_plus:", xs_plus)
print("type(xs_plus):", type(xs_plus))
