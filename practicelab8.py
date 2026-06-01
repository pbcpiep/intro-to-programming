num =int(input("enter a positive integer greater than 1 "))
prime == 
if num <=1:
    exit()
else:
    for i in range(2, num):
        if num % i ==0:
            print("number is not prime")
            
    else:
        while num % i !=0:
                
            newnum= num-1
            num = num/(newnum)
            
        print("number is prime")
            
    
  #  8