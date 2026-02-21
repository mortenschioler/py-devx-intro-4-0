import argparse
import random

outcomes = {
    "paper": ["rock"],
    "scissors": ["paper"],
    "rock": ["scissors"]
}


def beats(player_hand, opponent_hand):
    return opponent_hand in outcomes[player_hand]


def value(player_hand, opponent_hand):
    """The "value" of a game in Game Theory is the objective result. returns -1, 0, or 1 for player loses,
    draws and wins, respectively.
    
    Arguments:
    player_hand -- string
    opponent_hand -- string
    """
    if beats(player_hand, opponent_hand):
        return 1
    elif beats(opponent_hand, player_hand):
        return -1
    else:
        return 0

def play(player_hand, opponent_hand):
    outcome = value(player_hand, opponent_hand)
    if outcome == 1:
        return "You win!"
    elif outcome == 0:
        return "It's a tie."
    elif outcome == -1:
        return "You lose."
    else:
        raise RuntimeError('An unknown internal error occured.')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Play a game of Rock, Paper, Scissors.")
    parser.add_argument("--hand", type=str, choices=[
                        "paper", "scissors", "rock"], help="Your hand ('paper', 'scissors', or 'rock')")

    args = parser.parse_args()
    player_hand = args.hand

    # Choose a random hand for the opponent
    opponent_hand = random.choice(["paper", "scissors", "rock"])

    print(f"You chose: {player_hand}")
    print(f"The script chose: {opponent_hand}")
    print(play(player_hand, opponent_hand))
