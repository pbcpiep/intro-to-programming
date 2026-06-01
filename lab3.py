def main():
    
    temp = input("is it cold? ").lower()
    tired = input("are you tired? ").lower()
    
    if (temp == "yes"):
        if (tired == "yes") :
            print ("Stay inside and read a book")
        else:
            print ("Go skiing")
    else:
        if (tired == "yes"):
            print ("Take a nap outside")
        else:
            print ("Go running")    
main()
