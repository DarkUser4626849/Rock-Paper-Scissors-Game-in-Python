#Rock, Paper, Scissors Game
import random

user_action = input("Enter choice rock, paper or scissors: ") # choice of movements
possible_action = ["rock", "paper", "scissors"] # options
computer_action = random.choice (possible_action)
print(f"\nyou chose {user_action}, computer chose {computer_action}.\n")

#case tie
if user_action == computer_action: 
    print(f"Both players selected {user_action}. Its a tie")
#case from choosing rocks
elif user_action == "rock":
    if computer_action == "scissors":
        print("Rock smashes scissors! You win!")
    else:
        print("Paper covers rock! You Lose!")
#case from choosing paper
elif user_action == "paper":
    if computer_action == "rock":
        print("Paper covers rock! You win!")
    else:
        print("Scissors cuts paper! You lose!")
#case from choosing scissors
elif user_action == "scissors":
    if computer_action == "paper":
        print("Scissors cuts paper! You win!")
    else:
        print("Rock smashes scissors!, You lose!")
