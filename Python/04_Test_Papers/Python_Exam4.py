# Q1. Print Cumulative Characters of a String

# Write a Python function that accepts a string and prints the characters cumulatively, starting from the first character and adding one character in each iteration.

# Input:
# Enter the string: Python

# Output:
# P
# Py
# Pyt
# Pyth
# Pytho
# Python


# Q2. Reverse the Order of Words in a String

# Write a Python function that accepts a sentence and reverses the order of words without reversing the individual characters of each word.

# Input:
# Enter the string: Python is easy to learn

# Output:
# learn to easy is Python


# Q3. Count Uppercase and Lowercase Character Matches

# Write a Python function that accepts a string and counts the characters whose uppercase form is also present in the original string.

# Input:
# Enter the string: aAbBcC

# Output:
# Count: 6


# Q4. Find the Largest Word in a Sentence

# Write a Python function that accepts a sentence and returns the longest word based on its length.

# Input:
# Enter the Sentence: Python programming is interesting

# Output:
# programming

#1
def character(s):
    re = ''
    for chr in s:
        re += chr
        print(re) 
s = input("Enter the string: ")
character(s)

# #2
def reverse(s):
    splitted = s.split(' ')
    re = ''
    for i in splitted:
        re = i + ' ' + re
    return re
s = input("Enter the string: ")
print(reverse(s))

# #3
def counts(s):
    count = 0
    
    for ch in s:
        if ch.lower():
            if ch.upper() in s:
                count += 1
    return count
s = input("Enter the string: ")
x = counts(s)
print(f"Count:{x}")

#4
def largest(s):
    words = s.split()
    large = ''
    for x in words:
        if len(x) > len(large):
            large = x
    
    return large
s = input("Enter the Sentence: ")
print(largest(s))

