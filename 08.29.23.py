def main():
    
    print("Hello, world!")
    
    name = "Peyton"
    
    print(name)   
    number1 = 5   
    number2 = 4
    total = number1 + number2
    print(total)
    
    #TODO go to the store
    
    
    username = input("What's your name? ") # will pause execution until user input
    print(username)
    print(f"Hey {username}, how are you today?")
    print(f"The sum of {number1} and {number2} is {number1+number2}")
    #this is complete gibberish

    #to avoid a linebreak
    print("hello", end= " ")
    print("wwwworld")
    
    fav_num = int(input("What's your favorite number?"))
    print(f"Your number is {fav_num}")
    one_more = fav_num + 1
    print("add one more and we got ")
    print(one_more)
    print("boom shakalaka!!!!")
    
    
main()