import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day46.lc724_find_pivot_index import Solution


def test_724_pivot_index():
    sol = Solution()
    assert sol.pivotIndex([1, 7, 3, 6, 5, 6]) == 3
    assert sol.pivotIndex([1, 2, 3]) == -1
    assert sol.pivotIndex([2, 1, -1]) == 0
    assert sol.pivotIndex([5]) == 0
    assert sol.pivotIndex([0, 0, 0]) == 0
    assert sol.pivotIndex([1, 2, 3, 3]) == 2
