import unittest
import pytest  # pyright: ignore[reportMissingImports]
import rps_game
from rps_game import Hand
import sys
from unittest.mock import patch
from contextlib import redirect_stdout
import io
import random


class TestHand(unittest.TestCase):

    @pytest.mark.unit
    def setUp(self):
        self.paper = Hand('paper')
        self.scissors = Hand('scissors')
        self.rock = Hand('rock')

    @pytest.mark.unit
    def test_paper_vs_rock(self):
        outcome = self.paper.play("rock")
        self.assertEqual(outcome, "paper wins against rock!")

    @pytest.mark.unit
    def test_scissors_vs_paper(self):
        outcome = self.scissors.play("paper")
        self.assertEqual(outcome, "scissors wins against paper!")

    @pytest.mark.unit
    def test_rock_vs_scissors(self):
        outcome = self.rock.play("scissors")
        self.assertEqual(outcome, "rock wins against scissors!")

    @pytest.mark.unit
    def test_tie(self):
        outcome = self.rock.play("rock")
        self.assertEqual(outcome, "It's a tie Both rock and rock played.")

    @pytest.mark.unit
    def test_scissors_beat_paper(self):
        cli_args = ["", "--hand", "scissors"]
        opponent_hand = "paper"
        # this file will capture stdout
        f = io.StringIO()
        with redirect_stdout(f):
            # FIXME big implementation detail leaks here, high-maintenance, but also high-value
            # stub cli args
            with patch.object(sys, 'argv', cli_args):
                # stub random choice
                with patch.object(random, 'choice', lambda _: opponent_hand):
                    rps_game.main()
        outcome = f.getvalue()
        self.assertEqual(
            outcome,
            'You chose: scissors\nThe script chose: paper\nscissors wins against paper!\n'
        )


if __name__ == '__main__':
    unittest.main()
