from day48.lc74_search_2d_matrix import Solution


M = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]


def test_present():
    assert Solution().searchMatrix(M, 3) is True


def test_absent():
    assert Solution().searchMatrix(M, 13) is False


def test_last_cell():
    assert Solution().searchMatrix(M, 60) is True


def test_below_all():
    assert Solution().searchMatrix(M, 0) is False


def test_single_cell():
    assert Solution().searchMatrix([[1]], 1) is True
