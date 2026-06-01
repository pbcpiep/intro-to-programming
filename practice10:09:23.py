def main():
    hour = int(input("enter an hour between 0 and 23 "))
    if (hour < 0) or (hour > 23):
        exit()
    else:
        minu= int(input("enter a minute between 0 and 59 "))
        if (minu <0) or (minu> 59):
            exit()
        else:
            wait = int(input("enter an amount of wait time in minutes "))
                #if third % 60 == 0:
           # if (second + third)%60 
            #       23 + 39
            total = wait + minu
            if hour 
                if total% 60 == 0:
                    total =00
                if total % 60 >0:
                    total= total%60
                
            print(f"{hour}:{total} ")
            
main()