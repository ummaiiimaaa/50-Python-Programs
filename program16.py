Program 16: Reverse a Number
num = 4567
reverse = 0
while num > 0:
  digit = num % 10
  reverse = reverse * 10 + digit
  num //= 10
print("Reversed number:", reverse)
Output:
Reversed number: 7654
