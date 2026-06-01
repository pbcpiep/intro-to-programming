def main():
    num1 = int(input("Please enter an integer: "))
    num2 = int(input("Please enter another integer: "))
    
    #we will have a better way to do this next part
    
    if num1 < num2:
        print("First number is smaller")
    elif num1 > num2:
        print("First number is larger")
    else: #last option doesn't need a true or false condition
        print("The numbers are the same")
main()