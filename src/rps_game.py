import argparse
import random

def play(player_hand, opponent_hand):
    # Define the winning logic
    outcomes = {
        "paper": ["rock"],
        "scissors": ["paper"],
        "rock": ["scissors"]
    }
    # Check if the hand wins
    if opponent_hand in outcomes[player_hand]:
        return f"{player_hand} wins against {opponent_hand}!"
    elif player_hand == opponent_hand:
        return f"It's a tie Both {player_hand} and {opponent_hand} played."
    else:
        return f"{opponent_hand} wins against {player_hand}."

if __name__ == "__main__":
   parser = argparse.ArgumentParser(description="Play a game of Rock, Paper, Scissors.")
   parser.add_argument("--hand", type=str, choices=["paper", "scissors", "rock"], help="Your hand ('paper', 'scissors', or 'rock')")

   args = parser.parse_args()
   player_hand = args.hand

   # Choose a random hand for the opponent
   opponent_hand = random.choice(["paper", "scissors", "rock"])

   print(f"You chose: {player_hand}")
   print(f"The script chose: {opponent_hand}")
   print(play(player_hand, opponent_hand))
   