def main():
    for i in range(1,101):
        if ((i % 7 == 0) and (i % 5 == 0)):
            print("FizzBuzz")
        #elif (i == 0):
        #    print(0)
        elif (i % 5 == 0):
            print("Fizz")
        elif (i % 7 == 0):
            print("Buzz")
        else:
            print(i)
        
main()