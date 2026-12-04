from day49.lc287_find_duplicate import Solution

def test_basic():
    assert Solution().findDuplicate([1, 3, 4, 2, 2]) == 2

def test_early():
    assert Solution().findDuplicate([3, 1, 3, 4, 2]) == 3

def test_pair():
    assert Solution().findDuplicate([1, 1]) == 1

def test_adjacent():
    assert Solution().findDuplicate([2, 2, 2, 2, 2]) == 2

def test_middle():
    assert Solution().findDuplicate([5, 4, 3, 2, 1, 4]) == 4
