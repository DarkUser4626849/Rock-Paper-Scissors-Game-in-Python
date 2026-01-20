#Rock, Paper, Scissors Game
import random

user_action = input("Enter choice rock, paper or scissors: ") # choice of movements
possible_action = ["rock", "paper", "scissors"] # options
computer_action = random.choice (possible_action)
print(f"\nyou chose {user_action}, computer choce {computer_action}.\n")

if user_action == computer_action: # Tie, Neither is Winner
    print(f"Both players selected {user_action}. Its a tie")
elif user_action == "rock":
    if computer_action == "scissors":
        print("Rock smashes scissors! You win!")
else:
    print("Paper covers rock! You Lose!")
if user_action == "paper":
 if computer_action == "rock":
    print("Paper covers rock! You win!")
else:
    print("Scissors cuts paper! You lose!")
if user_action == "scissors":
 if computer_action == "paper":
    print("Scissors cuts paper! You win!")
else:
    print("Rock smashes scissors!, You lose!")


