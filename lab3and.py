def main():
    temp = input("is it cold? ").lower()
    tired = input("are you tired? ").lower()
    
    if (temp == "yes") and (tired == "yes") :
        print ("Stay inside and read a book")
    elif (temp == "yes") and (tired == "no") :
        print("Go skiing")
    elif (temp == "no") and (tired == "yes"):
        print("Take a nap outside")
    else:
        print("Go running")
        
main()