def main():
    sen = input("Enter a sentence ")
    sen= sen.lower()
    every_letter_list =[0] * 26
    a_list=[]
    for let in sen:
        if 'a' <= let <= 'z':
            every_letter_list[ord(let) - ord('a')] += 1
    
    print("Letter counts:")
    for i in range(26):
        print(f"{chr(ord('a') + i)}: {letter_counts[i]}")
    for i in sen:
        if i.isalnum():
           a_list.append(i)
        else:
            print("don't include")
    print(a_list) 
main()
