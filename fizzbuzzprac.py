def fizz(i:int)-> bool:
    if i % 5 == 0 :
        print("Fizz")
    return i
def buzz(i:int)-> bool:
    if i % 7 == 0:
        print("Buzz")
    return i 
def main():
    i = 1
    while i<101:
        print(i)
        if (buzz(i)== True) and (fizz(i) == True):
            print("fizzbuzz")
        elif (buzz(i)== True):
            print(buzz(i))
        elif(fizz(i) == True):
            print(fizz(i))
        else:
            print(i)
        i = i + 1
main()