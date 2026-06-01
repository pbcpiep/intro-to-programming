from typing import List
# Prinitng_list function checks the length of the prints the words
# the if else action makes sure to include all types of user inputs
# this function correct the printed list based off the length
def check_words(Words:list) -> None:
    
    if len(Words) == 1:
        print(Words[0] + '.')
    elif len(Words) == 2:
        print(Words[i], " and", Words[i+1], ".")
    else:
        for i in range(0, len(Words)):
            print(Words[i], ",", Words[i+1], end=".")

       # print(f"The current list is: ", end="")
       # print( Words[0]
#This function loops through through all the
       
def main():
    
    w = int(input("How many words will the total list be? "))
    
    all_words = []
    
    for i in range(0, w):
        
        n = input("Please enter a word in my list ")
        
        all_words.append(n)
        
        print("the current list is: ",end= "")
        
        check_words(all_words)
        
    print("goodbye")
        
main()