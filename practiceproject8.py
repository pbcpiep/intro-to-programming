def main():
    row = int(input("How many rows would you like? "))
    col = int(input("How many colomns would you like? "))
    #table = [[None for col in range(10)] for row in range(10)]
    twod = [[""for row in range(row)] for col in range(col)]
    #print (twod)
    
    for i in range(0,(row - 1)):
        for i in range(0, (col -1)):
            editr = int(input(f"Please enter a row between 1 and {row} (-1 to quit) "))
            editc = int(input(f"Please enter a column between 1 and {col}( -1 to quit) "))
            
            if (editr == -1) or (editc ==-1):
                exit()
            elif (editr> row) or (editc >col):
                exit()
            #elif 
           # elif len(editr) !=2:
          #      while (len(editr)!= 2) is True:
         #           inir = input("add intials")
            else:
                inic = input("Please enter 2 intials ")
            twod = [inic]
            twod = twod[AB][editc]
            print (twod)
            
main()