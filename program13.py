Program 13: Prime Number Checker
num = 17
count = 0
for i in range(1, num + 1):
  if num % i == 0:
    count += 1
if count == 2:
  print(num, "is a prime number")
else:
  print(num, "is not a prime number")
Output:
17 is a prime number
