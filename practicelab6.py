def main():
    amount= int(input("How many numbers do you plan to put in? "))
    if amount < 1 or amount >10:
        exit()
    elif 10>= amount >=1:
        if amount == 1:
            first= float(input("Please enter your first number "))
            average = first/1
            print (f"Your average is {average}")
        elif amount == 2:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            average = (first + second)/2
            print (f"Your average is {average}")
        elif amount == 3:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            average = (first + second + third)/3
            print (f"Your average is {average}")
        elif amount ==4:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            fourth= float(input("Please enter your fourth number "))
            average = (first + second + third+ fourth)/4
            print (f"Your average is {average}")
        elif amount == 5:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            fourth= float(input("Please enter your fourth number "))
            fifth= float(input("Please enter your fifth number "))
            average = (first + second + third+ fourth + fifth)/5
            print (f"Your average is {average}")  
        elif amount == 6:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            fourth= float(input("Please enter your fourth number "))
            fifth= float(input("Please enter your fifth number "))
            sixth = float(input("Please enter your sixth number "))
            average = (first + second + third+ fourth + fifth + sixth)/6
            print (f"Your average is {average}")
        elif amount == 7:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            fourth= float(input("Please enter your fourth number "))
            fifth= float(input("Please enter your fifth number "))
            sixth = float(input("Please enter your sixth number "))
            seven = float(input("Please enter your seventh number "))
            average = (first + second + third+ fourth + fifth + sixth)/7
            print (f"Your average is {average}")
        elif amount == 8:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            fourth= float(input("Please enter your fourth number "))
            fifth= float(input("Please enter your fifth number "))
            sixth = float(input("Please enter your sixth number "))
            seven = float(input("Please enter your seventh number "))
            eight = float(input("Please enter your eight number "))
            average = (first + second + third+ fourth + fifth + sixth + eight)/8
            print (f"Your average is {average}")
        elif amount == 9:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            fourth= float(input("Please enter your fourth number "))
            fifth= float(input("Please enter your fifth number "))
            sixth = float(input("Please enter your sixth number "))
            seven = float(input("Please enter your seventh number "))
            eight = float(input("Please enter your eight number "))
            nine = float(input("Please enter your nine number "))
            average = (first + second + third+ fourth + fifth + sixth + eight+ nine)/9
            print (f"Your average is {average}")
        elif amount == 10:
            first= float(input("Please enter your first number "))
            second= float(input("Please enter your second number "))
            third= float(input("Please enter your third number "))
            fourth= float(input("Please enter your fourth number "))
            fifth= float(input("Please enter your fifth number "))
            sixth = float(input("Please enter your sixth number "))
            seven = float(input("Please enter your seventh number "))
            eight = float(input("Please enter your eigth number "))
            nine = float(input("Please enter your nineth number "))
            ten = float(input("Please enter your tenth number "))
            average = (first + second + third+ fourth + fifth + sixth + eight+ nine+ ten)/10
            print (f"Your average is {average}")
    else: exit()                  
main()