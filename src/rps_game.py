import argparse
import random

class Hand:
   def __init__(self, name):
       self.name = name

   def play(self, opponent_hand):
       opponent = opponent_hand.name
       # Define the winning logic
       outcomes = {
           "paper": ["rock"],
           "scissors": ["paper"],
           "rock": ["scissors"]
       }
       # Check if the hand wins
       if opponent in outcomes[self.name]:
           return f"You win!"
       elif self.name == opponent:
           return f"It's a tie."
       else:
           return f"You lose."

if __name__ == "__main__":
   parser = argparse.ArgumentParser(description="Play a game of Rock, Paper, Scissors.")
   parser.add_argument("--hand", type=str, choices=["paper", "scissors", "rock"], required=True, help="Your hand ('paper', 'scissors', or 'rock')")

   args = parser.parse_args()
   player_hand = Hand(args.hand)

   # Choose a random hand for the opponent
   opponent_hand = Hand(random.choice(["paper", "scissors", "rock"]))

   print(f"You chose: {player_hand.name}")
   print(f"The script chose: {opponent_hand.name}")
   print(player_hand.play(opponent_hand))
   