
import unittest

from modules.score_calculator import calculate_player_score


class TestFantasyScoring(unittest.TestCase):

    def setUp(self):

        self.performance = {
            "scored": 0,
            "faced": 0,
            "fours": 0,
            "sixes": 0,
            "bowled": 0,
            "maiden": 0,
            "given": 0,
            "wkts": 0,
            "catches": 0,
            "stumping": 0,
            "ro": 0
        }

    def test_batting_runs(self):

        self.performance["scored"] = 40

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Batting"], 20)

    def test_half_century_bonus(self):

        self.performance["scored"] = 50

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Batting"], 30)

    def test_century_bonus(self):

        self.performance["scored"] = 100

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Batting"], 60)

    def test_strike_rate_bonus(self):

        self.performance["scored"] = 45
        self.performance["faced"] = 50

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Batting"], 24)

    def test_boundary_points(self):

        self.performance["fours"] = 3
        self.performance["sixes"] = 2

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Batting"], 7)

    def test_wicket_points(self):

        self.performance["wkts"] = 3

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Bowling"], 35)

    def test_five_wicket_bonus(self):

        self.performance["wkts"] = 5

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Bowling"], 60)

    def test_economy_bonus(self):

        self.performance["bowled"] = 4
        self.performance["given"] = 12

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Bowling"], 7)

    def test_fielding_points(self):

        self.performance["catches"] = 1
        self.performance["stumping"] = 1
        self.performance["ro"] = 1

        result = calculate_player_score(self.performance)

        self.assertEqual(result["breakdown"]["Fielding"], 30)

    def test_total_score(self):

        self.performance["scored"] = 50
        self.performance["faced"] = 50
        self.performance["wkts"] = 3
        self.performance["catches"] = 1

        result = calculate_player_score(self.performance)

        self.assertEqual(result["total"], 77)


if __name__ == "__main__":
    unittest.main()
