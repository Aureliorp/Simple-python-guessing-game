print("welcome to the quiz!")

playing = input("do you wanna play?  ")

if playing != "yes":
    quit()
    
print("Okay! Let's goooo!")
score = 0

answer = input("What is Rafi favorite car brand? ")

if answer.lower() == "porsche":
    print("Correct!")
    score += 1
else: 
    print("Incorrect!")
    
    
answer = input("What is Rafi favorite video game? ")

if answer.lower() == "roblox":
    print("Awesome!")
    score += 1
else: 
    print("Incorrect!")
    
    
answer = input("What is Rafi favorite food? ")

if answer.lower() == "steak":
    print("WOW Good job!")
    score += 1
else: 
    print("Incorrect!")
    
    
answer = input("What is Rafi favorite soccer player? ")

if answer.lower() == "neymar":
    print("Correct!")
    score += 1
else: 
    print("Incorrect!")

print("You got " + str(score) + " correct!")
print("You got " + str((score / 4)  * 100))

