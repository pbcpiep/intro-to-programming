import math
def is_even(num: int)-> bool :
    return num % 2 == 0
def is_prime(num: int) -> bool:
    i= 2
    prime = True
    while i <= math.sqrt(num):
        if (num % i == 0):
            return False
        i = i + 1
    if prime:
        return True
    else:
        return False

def main():
    num = int(input("Enter a number "))
    if is_even(num):
        print("your number is even")
        
    else:
        print("your number is not even")
    
    if is_prime(num):
        print("Your number is prime")
    else:
        print("your number is not prime")
        
main()