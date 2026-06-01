def main():
    x=6
    for i in range(0,4):
        if x> i:
            print(f"{x} ", end="")
        else:
            print(i)
        
        x= x-2
    print(x)
    
    #line 1 will print (6 , 4, 2, 2)
    
    #x    y
    #6    0 == 6
    #4    1 == 4
    #2    2 == 2
    #0    3 == 3
    #-2   4 == 4
    
    # 6 4 2 WILL ALL BE ON ONE LINE ::: THE 2 IS NOT THE X VALUE BUT THE I VALUE
    # THEN IT PRINTS THE X BECUASE OF LINE 10 which is -2
    

    
    
main()