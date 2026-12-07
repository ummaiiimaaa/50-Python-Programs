Program 36: Find Common Elements in Two Lists 
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
common = []
for item in list1:
  if item in list2:
    common.append(item)
print("Common elements:", common)
Output:
Common elements: [3, 4]
