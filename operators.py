def arithmetic(a, b):

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)

# Function call
arithmetic(10, 5)


# Increment and Decrement
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Increment =", a + 1)
print("Decrement =", b - 1)

# Equal or Not
if a == b:
    print("Both numbers are equal")
else:
    print("Both numbers are not equal")
    
# Relational Operators (<, <=, >, >=)
print("a < b =", a < b)
print("a <= b =", a <= b)
print("a > b =", a > b)
print("a >= b =", a >= b)

# Smaller and Larger Number
if a > b:
    print("Larger number =", a)
    print("Smaller number =", b)
elif b > a:
    print("Larger number =", b)
    print("Smaller number =", a)
else:
    print("Both numbers are equal")