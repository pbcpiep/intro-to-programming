def main():
    num = int(input("Please enter a number between 2 and 20 "))
    if (num <2) or (num>20):
        exit()
    else:
        for a in range(1, num+1):
            print(a, end="  ")
        print()
        for i in range(1, num+1):
            print("___", end="")
        print()
        print()
        for e in range(1, num+1):
            
            print(e, end = " ")
            
            print("|", end = " ")
            
            for m in range(1, num+1):
                print(m*e, end= " ")
            print()
            
main()