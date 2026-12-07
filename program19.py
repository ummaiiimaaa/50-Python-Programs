Program 19: Greatest Common Divisor (GCD)
a = 36
b = 24
while b != 0:
  a, b = b, a % b
print("GCD:", a)
Output:
GCD: 12
