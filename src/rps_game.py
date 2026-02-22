from modules.hand import Hand
import argparse
import random


def choose_random_hand():
    return Hand(random.choice(["paper", "scissors", "rock"]))


def main():
    parser = argparse.ArgumentParser(
        description="Play a game of Rock, Paper, Scissors.")
    parser.add_argument("--hand", type=str, choices=[
                        "paper", "scissors", "rock"], required=True, help="Your hand ('paper', 'scissors', or 'rock')")

    args = parser.parse_args()

    hand = Hand(args.hand)
    opponent_hand = choose_random_hand()
    print(f"You chose: {hand.name}")
    print(f"The script chose: {opponent_hand.name}")
    print(hand.play(opponent_hand.name))


if __name__ == "__main__":
    main()
