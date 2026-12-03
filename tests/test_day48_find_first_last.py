from day48.lc34_find_first_and_last import Solution


def test_basic_target():
    assert Solution().searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]


def test_target_absent():
    assert Solution().searchRange([5, 7, 7, 8, 8, 10], 6) == [-1, -1]


def test_all_target():
    assert Solution().searchRange([2, 2, 2, 2], 2) == [0, 3]


def test_empty():
    assert Solution().searchRange([], 0) == [-1, -1]


def test_single_hit():
    assert Solution().searchRange([1], 1) == [0, 0]
