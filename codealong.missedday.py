charlist = ['T', 'u', 'r', 'k', 'e', 'y', ' ', 'D', 'a', 'y']
stringdata = 'Turkey Day' 
#looping through a list or str
for c in charlist:
    print(c)#one at a time
    
print()
for c in stringdata:
    print (c)#one at a time
    
#with index
print()
    
for i in range(0, len(charlist)):
    print(charlist[i])
print()    
for i in range(0, len(stringdata)):
    print(stringdata[i])
print()
print (f"index 1 is: {charlist[1]}")
print (f"index 1 is: {stringdata[1]}")

for i in stringdata:
    if i.isspace(): #spaces, tabs, etc count as space
        print (f"'{i}' is a space")
    else:
        print (f"'{i}' is not a space")
        
for i in stringdata:
    if i.isalnum(): # checks if the character is alpha numeric
        print (f"'{i}' is a letter or number")
    else:
        print (f"'{i}' is not a letter or number")
        
#editing a list is legal
charlist[0] = 't' #100% legal
#stringdata[0] = 't' #this is not legal


#to edit a string you need a new one
string_to_list = list(stringdata)
string_to_list[0] = 't'
stringdata = ''.join(string_to_list)
print(stringdata)

#combine 2 strs together
part1 = "thanks"
part2 = "giving"
combined = part1 + part2 #glue them together in 1 str
print (part1)
print (part2)
print (combined)


# converting to ascII codes back to characters
ascii_a = ord('a')
print (ascii_a)

character_103 = chr(103)
print (character_103)

print (f"difference in ascii codes between a and c is: {ord('c') - ord('a')}")
#table = [[0.0 for col in range(width)] for row in range(height)]