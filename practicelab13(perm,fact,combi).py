def fact(num: int) -> int:
    num_fact = num
    while num != 1:  
        num_fact = num_fact*(num-1)
 
        num= num-1
        
    return num_fact

def perm(num2: int, r: int) -> float:
    
    num_perm = fact(num2)//fact(num2-r)  
    
    return num_perm
    
def combi(num2: int, r:int) -> float:
    
    comb = perm(num2, r)//fact(r)
    
    return comb

def main():
   
    num= int(input("Enter a number to be factorialed: "))
    
    num2= int(input("Choose a number 'n' for your permutation: "))
    
    r = int(input("Choose a number 'r' for how many groups you would want yours in: "))
    
    print ("Your number factorialed is:", fact(num))
    
    print("Your numbers permuation is:", perm(num2, r))
    
    print("The combinations from numbers 'n' and 'r' are:", combi(num2, r))
    
main()
