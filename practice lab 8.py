import math
num = int(input("enter a positive integer greater than 1 "))
if num<1:
    print("enter a number greater than one")
else:
    prime = True
    i = 2
    while i <= math.sqrt(num):
    
        if (num % i == 0):
            prime = False
            
        i = i + 1
    if prime:
        print(f"{num} is a prime number.")
    else:
        print("{num} is not a prime number")
