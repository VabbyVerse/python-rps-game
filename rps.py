import sys
import random
from enum import Enum

class RPS(Enum):
    ROCK = 1
    PAPER = 2
    SCISSOR = 3

playerscore = 0
computerscore = 0    

while playerscore < 3 and computerscore < 3:
    playerchoice = input("Enter choice...\n1 for Rock🪨,\n2 for Paper🧻 or\n3 for Scissor✂️:\n")
    player = int(playerchoice)
    if player < 1 or player > 3:
        sys.exit("you must enter 1, 2, or 3")

    computerchoice = random.choice("123")
    computer = int(computerchoice)

    print("")
    print("you chose " + str(RPS(player)).replace('RPS.','') + ".")
    print("computer chose " + str(RPS(computer)).replace('RPS.','') + ".")
    print("")

    if player == 1 and computer == 3:
        print("You WIN! this round✌️")
        playerscore += 1
    elif player == 2 and computer == 1:
        print("You WIN! this round✌️")
        playerscore += 1
    elif player == 3 and computer == 2:
        print("You WIN! this round✌️")
        playerscore += 1
    elif player == computer:
        print("Tie Game!😲")
    else:
        print("Computer Win! this round🤖")  
        computerscore += 1   

    print(f"Score → You: {playerscore} | Computer: {computerscore}")

if playerscore > computerscore:
    print("You WIN 🏆")
else:
    print("Computer Win 🏆")

