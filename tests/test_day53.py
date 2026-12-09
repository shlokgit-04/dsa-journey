from day53.lc33_search_rotated import search
from day53.lc78_subsets import subsets
from day53.lc322_coin_change import coin_change


def test_lc33():
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search([1], 0) == -1
    assert search([1], 1) == 0
    assert search([5, 1, 3], 5) == 0
    assert search([3, 1], 1) == 1


def test_lc78():
    assert subsets([]) == [[]]
    assert subsets([1]) == [[], [1]]
    out = subsets([1, 2, 3])
    assert len(out) == 8
    assert sorted(out) == sorted([
        [], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]
    ])


def test_lc322():
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 2147483647], 2) == 2
    assert coin_change([186, 419, 83, 408], 6249) == 20
