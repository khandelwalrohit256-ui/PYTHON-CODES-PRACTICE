name = input("enter your name ->")
import random as rn 
def playgame():
    j = 1 
    while j <= 10:
            
        if n ==  rand:
            print("congratulations...!")
            print(f"You guessed the number in {j} attempts. ")
            print("The number is",rand)
            play = input("Do you want to play again please type yes or no")
            if play == "yes":
                continue
            else:
                break
        elif j == 10 :
            if n != rand:
                print("OH, YOU lost")   
                print("the number is",rand)      
            break
                
        elif n != rand:
            if n < rand:
                print("TOO LOW..") 
                print(10-j,"chanches left...!")
                n = int(input("again guess a number -> ")) 
            else:
                print("TOO HIGH...") 
                print(10-j,"chanches left...!")
        
            n = int(input("again guess a number -> ")) 
        j+=1 
while True :
    print("welcome",name,". For start this game just type \"Start\"")
    i = input("").lower()
    rand = rn.randint(1,100)
    if i == "start":
        n = int(input("guess a number -> "))
        j = 1 
        playgame()
    elif i != "start" and i != "no":
        i = input("oh sorry, you type wrong word ,please type right word \"start\"->").lower()
    elif i == "no":
        print("AAPKA DIN SHUBH HO >>>>>")
        break
    
    