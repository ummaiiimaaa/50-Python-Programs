Program 14: Armstrong Number
num = 153
temp = numtotal = 0
while temp > 0:
  digit = temp % 10
  total += digit ** 3
  temp //= 10
if total == num:
  print(num, "is an Armstrong number")
else:
  print(num, "is not an Armstrong number")
Output:
153 is an Armstrong number
