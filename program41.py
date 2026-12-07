Program 41: Check Leap Year 
year = 2024
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
  print(year, "is a leap year")
else:
  print(year, "is not a leap year")
Output:
2024 is a leap year
