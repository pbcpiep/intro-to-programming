from typing import List

#input: a list of integers
# action: print out the values
#return: none

def print_elements(numbers: List[int]) -> None:
    numbers
    for item in numbers:
        print(item, end=" ")
    print()#end of line
    
#input: a list of integers
    #action: print ou tboth the values and index we're at
    #reutrn: none
def print_elements_and_indices(numbers: List[int]) -> None:
    #here we do care about indices, so use range()
    for i in range(0, len(numbers)):
        print(f"{numbers[i]} is at index {i}")
def main():
    
    my_numbers = [5, 2, 4, 8, 0, 2, 9, -1]
    
    print_elements(my_numbers)
    print_elements_and_indices(my_numbers)
    #the next line does not work
   # print_elements(2)
    
    print(my_numbers[0])
    print(my_numbers)
    
    for num in my_numbers:
        print(num, end = " ")
        
    print()#line break
    
    for i in range(0, len(my_numbers)):
        print(my_numbers[i], end = " ")
        
    print()#line break
    
   #i was just messing around
   #for e in my_numbers:
    #print(num, end =" ")
        
    print()#line break
    
    print(my_numbers[7])#last element
    
    print(my_numbers[-1])#starts at the last number and just goes backwards
    
    print() #line break
    
    #add a new value to the end of the list
    my_numbers.append(10)
    print(my_numbers[8])
    my_numbers.append(11)
    print(my_numbers[9])
    
    print() #Line break
    
    my_words =["Winter", "Spring", "Summer", "Winter"]
    my_words[3] = "Fall"
    print(my_words[3])
    print(my_words)
        
    
main()
