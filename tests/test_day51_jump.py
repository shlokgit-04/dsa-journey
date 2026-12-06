from day51.lc55_jump_game import can_jump


def test_examples():
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False


def test_edges():
    assert can_jump([0]) is True
    assert can_jump([1]) is True
    assert can_jump([0, 1]) is False
    assert can_jump([1, 0, 1]) is False
    assert can_jump([2, 0, 0]) is True
    assert can_jump([1, 1, 1, 1]) is True
    assert can_jump([5, 0, 0, 0, 0]) is True
