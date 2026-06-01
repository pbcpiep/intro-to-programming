#define seating chart function
def seating_array(lst):
#this function uses the latter function and creates the 2d list from those inputs
    row = len(lst)
    col = len(lst[0])
    rowp = 1
    colp = 0
    n = []
    length = 1
    # when row is not -1
    while (rowp!=-1):
    #console input of row position
        rowp = int(input(f"Please enter a row between 1 and {row} (-1 to quit) "))
        # in the case row is -1
        if (rowp ==-1):
            print("Goodbye")
            break
            #in the case row is not -1
        else:
            while(rowp ==0 or rowp>row):
                rowp = int(input(f"Please enter a row between 1 and {row} (-1 to quit) "))
            while(colp == 0 or colp>col):
                #console inputs the column position
                colp = int(input(f"Please enter a column between 1 and {col}( -1 to quit) "))
            #time to enter in intials
            length = 1
            while (length!=2):
                init=input("Please enter 2 intials ")
                length = len(init)
                if (length ==2):
                    for i in range (0,row):
                        n = []
                        for j in range(0,col):
                            #puts initial into the correct place
                            if (i == rowp-1) and (j == colp-1):
                                lst[i][j] = init
                    print_chart(lst)
                    colp = 0
#defining printing function
def print_chart(lst):
    row=len(lst)
    col=len(lst[0])
    for i in range(row):
        for j in range(col):
            print(lst[i][j], end="")
        print()
        
        
def main():
    row = 0
    col = 0
    #input of row and column
    while(row <= 0):
        row = int(input("How many rows would you like? "))
    while (col <= 0):
        col = int(input("How many colomns would you like? "))
        
    lst = []
    # creates a 2nd list with the dashed lines for empty spaces
    for i in range(row):
        n = []
        for j in range(col):
            n.append("__")
        lst.append(n)
    seating_array(lst)
    
    
main()
    
            