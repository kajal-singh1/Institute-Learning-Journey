#1 Swap values of two objects without using 3rd reference
# Hint: One multiplication and two divisions

x = int(input("Enter the 1st value: "))
y = int(input("Enter the 2nd value: "))

# Both values must be non-zero

if x != 0 and y != 0:
    x = x * y
    y = x / y
    x = x / y

    print(f"x = {x}")
    print(f"y = {y}")
else:
    print("Both values must be non-zero")