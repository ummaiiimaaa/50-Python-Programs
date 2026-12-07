Program 15: Palindrome Number
Code:
num = 121
reverse = int(str(num)[::-1])
if num == reverse:
  print(num, "is a palindrome")
else:
  print(num, "is not a palindrome")
Output:
121 is a palindrome
