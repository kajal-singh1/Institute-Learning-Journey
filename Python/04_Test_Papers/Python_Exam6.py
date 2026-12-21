
# Q1. Word Frequency Counter
# Write a Python function that accepts a sentence and returns a dictionary containing each word and its frequency of occurrence.

# Input:
# "python is easy python is powerful"

# Output:
# {'python': 2, 'is': 2, 'easy': 1, 'powerful': 1}


# Q2. Merge Two Dictionaries
# Write a Python function to merge two dictionaries. If a key is present in both dictionaries, store its values in a list. If a key is present in only one dictionary, retain its original value.

# Input:
# d1 = {'a': 10, 'b': 20, 'c': 30}
# d2 = {'b': 40, 'd': 60}

# Output:
# {'a': 10, 'b': [20, 40], 'c': 30, 'd': 60}


# Q3. Group Dictionary Keys by Values
# Write a Python function that accepts a dictionary and creates a new dictionary where the original values become keys and the corresponding original keys are stored in lists.

# Input:
# d = {'a': 10, 'b': 20, 'c': 10, 'd': 30, 'e': 20}

# Output:
# {10: ['a', 'c'], 20: ['b', 'e'], 30: ['d']}


# Q4. Group Words by First Character
# Write a Python function that accepts a list of words and groups them into a dictionary based on their first character.

# Input:
# ['apple', 'ant', 'ball', 'bat', 'cat', 'car']

# Output:
# {'a': ['apple', 'ant'], 'b': ['ball', 'bat'], 'c': ['cat', 'car']}


#1
def frequency(s):
    freq = {}
    words = s.split()
    for word in words:
        if word not in freq:
            freq[word] = 1
        else:
            freq[word] +=1
    return freq
s = input("Enter the sentence: ")
print(frequency(s))

#2
def merged(ip1, ip2):
    result = ip1.copy()

    for key, value in ip2.items():
        if key in result:
            result[key] = [result[key], value]
        else:
            result[key] = value
    return result
ip1 = eval(input("Enter first Dictionary: "))
ip2 = eval(input("Enter second Dictionary: "))
print(merged(ip1, ip2))

#3
def duplicates(d):
    result = {}
    for x,y in d.items():
        if y not in result:
            result[y] = []
        result[y].append(x)
    return result
d = eval(input("Enter the dictionary: "))
print(duplicates(d))


#4
def grouped(lst):
    groups = {}
    for word in lst:
        key = word[0]
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return groups
lst = eval(input("Enter the input: "))
print(grouped(lst))


