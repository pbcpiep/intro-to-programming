#Peyton Baker
def main():
    
    cred = int(input("How many credits do you have? "))
    
    if cred >= 122:
    
        majorCred = int(input("How many credits does your major require? "))
        
        taken_major_cred = int(input(f"Of your {majorCred} credits, how many did you take at bethel? "))       
            
        if taken_major_cred >= (majorCred//2):
                    
            recent_credits = int(input("Of your most recent 35 credits, how many did you take at bethel? "))
                   
            if recent_credits >= 28:
                        
                GPA = float(input("What is your GPA? "))
                        
                if 3.6>GPA >=2:
                                
                    print("You graduate. Congragulations!)")
                                    
                elif 3.75> GPA >=3.6 :
                                
                    cred_complete1 = int(input("How many of your credits did you complete at Bethel? "))
                                
                    if cred_complete1>=68:
                                
                        print("You graduate with Cum Laude. Congragulations!")
                        
                    else: print("You graduate. Congragulations!)")
                                
                elif 3.9> GPA >=3.75:
                            
                    cred_complete2 = int(input("How many of your recent credits did you complete at Bethel? "))
                                
                    if cred_complete2>=68:
                            
                        print ("You graduate with Magna Cum Laude. Congragulations!!")
                        
                    else: print("You graduate. Congragulations!")
                            
                elif GPA >= 3.9:
                            
                    cred_complete3 = int(input("How many of your recent credits did you complete at Bethel? "))
                                
                    if cred_complete3>=68:
                                
                        print("You graduate with Summa Cum Laude. Congragulations !!!")
                        
                    else: print("You graduate. Congragulations!")
                                                            
                else: print("All you need is a higher GPA to graduate!")
                        
            else: print("You need more recent credits at bethel.")
                
        else: print("You need to take more major credits at bethel.")
        
    else: print("Unfortunately you don't have enough credits to graduate.")
    
main()