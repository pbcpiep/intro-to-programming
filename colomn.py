
# input: none
# action: prompt and collect input from user
# return: size of table as an int
def get_input() -> int:
    # we could do fancier input checking, but this will do
    return int(input("Please enter a table size: "))


# input: size of table (number of columns)
# action: print top row of table
# return: none
def print_header(size: int) -> None:
    print("   |", end="")
    for col in range(1, size+1):
        # the ":4d" says we want each number to pad out to 4 spaces
        print(f"{col:4d}", end="")
    print()  # drop to next line
    # print horizontal line under header
    print("----", end="")
    for col in range(1, size+1):
        print("----", end="")
    print()  # done with this line


# input: size of table as int
# action: print the times table
# return: none
def print_table(size: int) -> None:
    # the header is special, so put that in a method to reduce the clutter
    print_header(size)
    # and now handle each row one at a time
    for row in range(1, size+1):
        # print the start of the row
        print(f" {row} |", end="")
        # and now go column by column
        for col in range(1, size+1):
            print(f"{row * col:4d}", end="")
        print()  # done with this line


# and now we're ready to trigger the process
print_table(get_input())