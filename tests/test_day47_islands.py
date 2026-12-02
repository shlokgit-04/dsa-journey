import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day47.lc200_number_of_islands import Solution


def grid(rows):
    return [list(r) for r in rows]


def test_islands_examples():
    sol = Solution()
    assert sol.numIslands(grid([
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ])) == 1
    assert sol.numIslands(grid([
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ])) == 3


def test_islands_edges():
    sol = Solution()
    assert sol.numIslands([]) == 0
    assert sol.numIslands(grid([["0", "0"]])) == 0
    assert sol.numIslands(grid([["1"]])) == 1
    assert sol.numIslands(grid([["1", "0", "1", "0", "1"]])) == 3
    assert sol.numIslands(grid([
        ["1", "0", "1"],
        ["0", "1", "0"],
        ["1", "0", "1"],
    ])) == 5
