from day51.lc448_disappeared_numbers import find_disappeared_numbers


def test_examples():
    assert find_disappeared_numbers([4, 3, 2, 7, 8, 2, 3, 1]) == [5, 6]
    assert find_disappeared_numbers([1, 1]) == [2]


def test_edges():
    assert find_disappeared_numbers([1]) == []
    assert find_disappeared_numbers([2, 2]) == [1]
    assert find_disappeared_numbers([1, 2, 3, 4]) == []
    assert find_disappeared_numbers([5, 4, 3, 2, 1]) == []
    # all same value
    assert find_disappeared_numbers([3, 3, 3]) == [1, 2]
