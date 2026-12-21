# Q1. Check Whether a List Is a Subsequence of Another List

# Write a Python function that accepts two lists: a search list and a main list. Check whether all elements of the search list appear in the main list in the same order, but not necessarily consecutively.

# Input:
# Enter search list: [1, 3, 5]
# Enter the list: [1, 2, 3, 4, 5, 6]

# Output:
# True


# Q2. Left Rotate a List by K Positions

# Write a Python function that accepts a list and an integer K. Rotate the list to the left by K positions and return the modified list.

# Input:
# Enter the list: [1, 2, 3, 4, 5]
# Enter the number of positions to be shifted: 2

# Output:
# [3, 4, 5, 1, 2]


# Q3. Find All Pairs Whose Sum Equals a Target

# Write a Python function that accepts a list of integers and a target value. Find and return all pairs of elements whose sum is equal to the target. Each pair should contain elements from different indices.

# Input:
# Enter the list: [2, 4, 3, 5, 7, 8, 1]
# Enter the target: 9

# Output:
# [(2, 7), (4, 5), (8, 1)]


# Q4. Separate Positive, Negative and Zero Elements

# Write a Python function that accepts a list of integers and rearranges the elements in the following order:
# 1. Positive numbers
# 2. Negative numbers
# 3. Zeros

# Maintain the original relative order of elements within each group.

# Input:
# Enter the list: [0, 5, -2, 3, 0, -7, 8]

# Output:
# [5, 3, 8, -2, -7, 0, 0]

#1
def sublist(lst1, lst2):
    j = 0
    for num in lst2:
        if j < len(lst1) and num == lst1[j]:
            j += 1
    return j == len(lst1) 
search = eval(input("Enter search list: "))
lst = eval(input("Enter the list:" ))
print(sublist(search, lst))

#2
def shifted(lst, k):
    return lst[k:] + lst[:k]
lst = eval(input("Enter the list: "))
k = int(input("Enter to be shifted number: "))
print(shifted(lst,k))

# #3
def pairs(lst,target):
    pairs = []
    for i in range(len(lst)):
        for j in range(i+1, len(lst)):
            if lst[i] + lst[j] == target:
                pairs.append((lst[i],lst[j]))
    return (pairs)
lst = eval(input("Enter the list: "))
target = int(input("Enter the number: "))
print(pairs(lst, target))


# #4
def move_zeros(lst):
    pos =  []
    zeros = []
    neg = []
    for num in lst:
        if num > 0:
            pos.append(num)
        elif num == 0:
            zeros.append(num)
        else:
            neg.append(num)
    return (pos + neg + zeros)
lst = eval(input("Enter the list: "))
print(move_zeros(lst))