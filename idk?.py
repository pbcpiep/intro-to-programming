# if we wanted an empty 2D array to store our 10x10 table
table = [[None for col in range(10)] for row in range(10)]

# double loop to fill in every combination of row and column
for row in range(0, len(table)):  # len(table) is how many rows we have
    for col in range(0, len(table[row])): # len(table[row]) is how many columns are in that row
        table[row][col] = (row+1)*(col+1) # times table stores row * col, but 1-based rather than zero-based

# we could also have a double loop to print our table

for row in range(0, len(table)):
    for col in range(0, len(table[row])):
        print(f"{table[row][col]: 4d}", end="") # print each column in this row
    print() # and once we get here the row is done, so move to the next line

print()
print()

# if we don't care about which index we're at, we could write our for loops like this instead:
for row in table: # grab the entire row as a list
    for item in row: # and from that row, grab the actual stored values one at a time
        print(f"{item: 4d}", end="") # print the item.  Note no index involved here
    print()