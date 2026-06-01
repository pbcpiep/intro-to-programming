def fact(num:int)-> int:
    factorial = num
    while num!=1:
        factorial = factorial*(num-1)
        num= num -1
    return factorial
def main():
    num = int(input("What number would you like factorialed? "))
    print(fact(num))
main()