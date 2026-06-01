from typing import List
import random 
#write a function that takes a list in numbers that
#input: a list of strings that might contain a target value,
#       also a target String that we're looking for
#action: try to locate the target n the list
#return: the index where we found the target, or -1 if we didn't find it
    #target = random.randint(0,9)
def find_item(my_list: List[str], target: str) -> int:
    b= [0,1,2,3,4,5,6,7,8,9,"billie"]
    target = b[10]
    for i in range(0, len(my_list)):
        if my_list[i] == target:
            return "We found the target" #we found it!
    # if we make it to here, we never found the target
    return "We did not find the target:\ "  #indiciate target was not found

    #demonstrate
b= [0,1,2,3,4,5,6,7,8,9,"billie"]
print(f"Searching for billie returns: {find_item(b, '3')}")
print(f"Searching for billie returns: {find_item(b, '11')}")

  # print(f"Searching for Jul returns: {find_item(example_list, 'Jul')}")


