import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day47.lc56_merge_intervals import Solution


def test_merge_examples():
    sol = Solution()
    assert sol.merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert sol.merge([[1, 4], [4, 5]]) == [[1, 5]]


def test_merge_edges():
    sol = Solution()
    assert sol.merge([]) == []
    assert sol.merge([[5, 7]]) == [[5, 7]]
    assert sol.merge([[1, 4], [2, 3]]) == [[1, 4]]
    assert sol.merge([[2, 3], [1, 4], [0, 1]]) == [[0, 4]]
    assert sol.merge([[1, 2], [3, 4], [5, 6]]) == [[1, 2], [3, 4], [5, 6]]
