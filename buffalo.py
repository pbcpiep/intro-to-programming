def main():
    word = "buffalo"
    n= int(input("how many words do you want? "))
    
    if n >0:
        sentence = "Buffalo"
        for i in range(n-1):
            
            sentence = sentence + " " + word
        sentence = sentence + "."
        print(sentence)
    else:
        print("try entering a positive integer")
    
    
main()