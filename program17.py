Program 17: Sum of Digits
num = 258
total = 0
while num > 0:
  total += num % 10
  num //= 10
print("Sum of digits:", total)
Output:
Sum of digits: 15
