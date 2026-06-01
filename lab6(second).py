def main():
    num = int(input("How many numbers do you plan to put in? "))
    sum = 0
    if num < 1 or num >10:
        exit()
    else:
            for i in range(1, num+1):
                n =float(input(f"Please enter a number "))
                sum = sum + n
                
                
            average=(sum/num)
            print(average)
            
main()