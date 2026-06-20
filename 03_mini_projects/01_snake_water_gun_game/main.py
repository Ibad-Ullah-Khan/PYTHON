import random

computer = random.choice([0,1,-1])
user_input = input("Enter your choise: ")
gameDict = {"s" : -1, "w": 1, "g": 0}
reverseDict = {-1 : "Snake", 1 : "Water", "Gun": 0}
user_choise = gameDict[user_input]
print(f"Computer chose: {reverseDict[computer]}\nYou chose: {reverseDict[user_choise]}")
if(computer == user_choise):
    print("Game Draw")
else:
    if(computer == -1 and user_choise == 0):
        print("Computer Win")
    elif(computer == -1 and user_choise == 1):
        print("You Win")
    elif(computer == 1 and user_choise == -1):
        print("You Win")
    elif(computer == 1 and user_choise == 0):
        print("Computer Win")
    elif(computer == 0 and user_choise == -1):
        print("Computer Win")
    elif(computer == 0 and user_choise == 1):
        print("You Win")
    else:
        print("Something Wrong")