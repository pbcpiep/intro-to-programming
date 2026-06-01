#block out empty memory to store a 10x10 table
table = [[None for col in range(10)] for row in range(10)]

#double loop to fill in every combination of row and column
for row in range(0, len(table)): # len(table) is how many rows we have
    #print('loop:', row+1)
    for col in range(0, len(table[row])): # len(table[row]) is how many itemsin this row
        table[row][col] = (row+1)*(col+1) # store the multiplication result, but row and col are 0-based
     #  print(col+1)
#note the table is a list of other lists        
print(table)

for row in range(0,len(table)):
    for col in range(0, len(table[row])):
        print(f"{table[row][col]: 5d}", end="") #:4d pads out to 4 spaces, stay on same line for whole row
    print() # go to next row, Insert linebreak

print()
print()
schmoogie= [[None for smo in range(10)] for poo in range(10)]

#double loop to fill in every combination of row and column
for poo in range(0, len(schmoogie)): # len(schmoogie) is how many rows we have
  #  print('loop:', row+1)
    for smo in range(0, len(schmoogie[poo])): # len(table[poo]) is how many itemsin this row
        print(f"{schmoogie[poo][smo]: 5d}", end="") #:4d pads out to 4 spaces, stay on same line for whole row
    print() # go to next row, Insert linebreak
print()
print()

# if we don't care about indicies,m we can use more compact looping code

for row in table:# grab entire row at a time as a list
    for item in row: #grab values out of that row one item at a time
        print(f"{item:8d}", end="") # print the item, note no indexing here
    print()