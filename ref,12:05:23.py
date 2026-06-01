# define function
def seating_chart(lst):
# 2d list takes row and column number
    r=len(lst)
    c=len(lst[0])
    rp=1
    cp=0
    a=[]
    l=1
    # when row position is not -1
    while(rp!=-1):
    # console input of row position
        rp=int(input('Please enter a row betwee 1 and '+ str(r) +'(-1 to quit) '))
        # if row position is -1
        if(rp==-1):
            print('Goodbye')
            break
        # if row position is not -1
        else:
            while(rp==0 or rp>r):
                rp=int(input('Please enter a row betwee 1 and '+ str(r) +'(-1 to quit) '))
            while(cp==0 or cp>c or cp==-1):
                # console input of column position
                cp=int(input('Please enter a column between 1 and ' + str(c) + ' '))
            # enter initial
            l=1
            while(l!=2):
                ch=input('Please enter 2 initials : ')
                l=len(ch)
                if(l==2):
                    for i in range(0,r):
                        a=[]
                        for j in range(0,c):
                            # put initial at correct row column location
                            if(i==rp-1 and j==cp-1):
                                lst[i][j]=ch
                        # call function to print new 2d list   
                    print_chart(lst)
                    cp=0
# define function
def print_chart(lst):
    r=len(lst)
    c=len(lst[0])
    for i in range(r):
        for j in range(c):
            print(lst[i][j], end = " ")
        print()
 
 
def main():
    r=0
    c=0
    # input of row and column numbers   
    while(r<=0):   
        r=int(input('How many rows are there? '))
    while(c<=0):
        c=int(input('How many columns are there? '))
 
    lst = []
    # initially create the 2d list with - character
    for i in range(r):
        a=[]
        for j in range(c):   
            a.append("__")
        lst.append(a)
    # call seat_chart function with 2d list as parameter
    seating_chart(lst)
 
 
if __name__ == "__main__":
    main()