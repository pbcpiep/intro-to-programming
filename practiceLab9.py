def main():
    1dec = int(input("Please enter a number between 0 and 255, -1 to quit: "))
    while dec != -1:
        if dec < 0 or dec > 255:
            print("That's not in the legal range.")
        else:
            print("In binary: ", end="")
            bitval = 128
            while bitval > 0:
                if dec >= bitval:
                    print("1", end="")
                    dec -= bitval
                else:
                    print("0", end="")
                bitval //= 2
            print() # end the line
        dec = int(input("Please enter a number between 0 and 255, -1 to quit: "))
    # if we get to here they must have entered -1 and we quit the loop
    print("Goodbye")
main()