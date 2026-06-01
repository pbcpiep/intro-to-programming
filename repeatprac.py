def repeat(n:int, m:str)-> None:
    for i in range(0,n):
        print(m, end="")
    return m
def main():
    print(repeat(9,'a'))
    
main()