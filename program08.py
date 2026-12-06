Program 08: Electricity Bill Calculator
units = 120
if units <= 100:
  bill = units * 2
else:
  bill = (100 * 2) + ((units - 100) * 5)
print("Units Consumed:", units)
print("Electricity Bill:", bill)
Output:
Units Consumed: 120
Electricity Bill: 300
