from typing import List
#write a function that takes a list in numbers that
#input: a list of strings that might contain a target value,
#also a target String that we're looking for
#action: try to locate the target n the list
#return: the index where we found the target, or -1 if we didn't find it
def find_MAX(b: List[int]) -> int: 
    for i in range(0, len(b)):
        if (b[i]< b[i+1]):
            x= i
        return x
            
    return " "  #indiciate target was not found
def main():
    b=[0,1,2,4,57,8,9,5,3]
    print(f"Searching for max returns: {find_MAX(b)}")
main()
  # print(f"Searching for Jul returns: {find_item(example_list, 'Jul')}")




