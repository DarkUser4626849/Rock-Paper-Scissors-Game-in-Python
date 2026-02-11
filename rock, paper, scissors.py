# Rock, Paper, Scissors Game
import random   #imports ´random` library

computer_choice = random.choice(["rock", "paper", "scissors"])  # choice of game

player_choice = input("rock, paper or scissors?: ")   # player_choice

if player_choice == "rock":
    print(f"player chose: ", player_choice)     # if player_choice = ´rock´, computer prints own answer
    print(f"computer chose: ", computer_choice)
if player_choice == "paper":
    print("player chose: ", player_choice)      # if player_choice = ´paper´ computer prints own asnwer
    print("computer chose: ", computer_choice)
if player_choice == "scissors":
    print("player chose: ", player_choice)      # if player_choice =  `scissors´ computer prints own answer
    print("computer chose: ", computer_choice)
if player_choice > computer_choice:
    print("player wins")
else:                                          # if player_choice have a difference from computer_choice computer prints: player wins, otherwise: computer wins
    print("computer wins")
if player_choice == computer_choice:           # if player_choice and computer_choice are the same, computer prints: even
    print("even")
