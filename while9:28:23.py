def main():
    n = int(input("Please enter a postitive integer: "))
    
    print (n, end= " ")
    count = 0
    while n !=1:
        if n%2 == 0: # if even
            n = n // 2 # double slash to kep it as in integer
        
        else: # must be odd
            n = (n*3)+1
        print(n, end= " ")
        count = count + 1
    print("We're done!")
    print(f"It looped {count} times")
    
    
    
    
main()
