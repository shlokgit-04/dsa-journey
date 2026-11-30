import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day45.lc121_best_time_to_buy_and_sell_stock import Solution as MaxProfit
from day45.lc283_move_zeroes import Solution as MoveZeroes
from day45.lc746_min_cost_climbing_stairs import Solution as MinCost


def test_121_max_profit():
    sol = MaxProfit()
    assert sol.maxProfit([7, 1, 5, 3, 6, 4]) == 5
    assert sol.maxProfit([7, 6, 4, 3, 1]) == 0
    assert sol.maxProfit([1]) == 0
    assert sol.maxProfit([2, 4, 1]) == 2
    assert sol.maxProfit([1, 2]) == 1
    # Best buy sits on the very first day.
    assert sol.maxProfit([2, 10, 1, 3]) == 8


def test_283_move_zeroes():
    sol = MoveZeroes()
    a = [0, 1, 0, 3, 12]
    assert sol.moveZeroes(a) == [1, 3, 12, 0, 0] and a == [1, 3, 12, 0, 0]
    assert sol.moveZeroes([0]) == [0]
    assert sol.moveZeroes([0, 0, 1]) == [1, 0, 0]
    assert sol.moveZeroes([1, 2, 3]) == [1, 2, 3]
    assert sol.moveZeroes([0, 0, 0, 0]) == [0, 0, 0, 0]


def test_746_min_cost_climbing_stairs():
    sol = MinCost()
    assert sol.minCostClimbingStairs([10, 15, 20]) == 15
    assert sol.minCostClimbingStairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6
    assert sol.minCostClimbingStairs([1, 2]) == 1
    assert sol.minCostClimbingStairs([5, 5]) == 5
    assert sol.minCostClimbingStairs([0, 0, 0, 0]) == 0
    assert sol.minCostClimbingStairs([1, 7, 8, 2]) == 9
