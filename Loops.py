# for loop
for i in range(10):
    print("Bright IT Career")
    
# while loop 1 to 20 numbers
i = 1

while i <= 20:
    print(i)
    i += 1
    
# Equal or Not equal
a = 10
b = 20

print(a == b)   
print(a != b)   

# Even or Odd numbers
for i in range(1, 11):

    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")
        
# Largest number
a = 10
b = 25
c = 15

if a > b and a > c:
    print(a, "is Largest")

elif b > a and b > c:
    print(b, "is Largest")

else:
    print(c, "is Largest")
    
# Even 10-20 numbers using while loop
i = 10

while i <= 20:

    if i % 2 == 0:
        print(i)

    i += 1
    
# do-while loop
i = 1

while True:
    print(i)
    i += 1

    if i > 10:
        break
    
    
# Armstrong number
number = 153
temp = number
sum = 0

while number > 0:
    digit = number % 10
    sum = sum + (digit ** 3)
    number = number // 10

if sum == temp:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
    
# Prime number
number = 4
count = 0

for i in range(1, number + 1):

    if number % i == 0:
        count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not Prime Number")
    
# Palindrome number
number = 121
temp = number
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10

if temp == reverse:
    print("Palindrome Number")
else:
    print("Not Palindrome Number")
    
# Even or Odd using switch case
number = 8

match number % 2:

    case 0:
        print("Even Number")

    case 1:
        print("Odd Number")
        
# Gender using match case
gender = 'F'

match gender:

    case 'M':
        print("Male")

    case 'F':
        print("Female")

    case _:
        print("Invalid Input")