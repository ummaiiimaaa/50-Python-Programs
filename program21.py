Program 21: Count Vowels in a String
word = "education"
count = 0
for letter in word:
  if letter in "aeiou":
    count += 1
print("Number of vowels:", count)
Output:
Number of vowels: 5
