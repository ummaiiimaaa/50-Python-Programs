Program 23: Find the Longest Word 
sentence = "Python is easy to learn"
words = sentence.split()
longest = max(words, key=len)
print("Longest word:", longest)
output:
Longest word: Python
