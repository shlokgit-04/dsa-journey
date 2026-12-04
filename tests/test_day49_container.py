from day49.lc11_container_with_most_water import Solution

def test_example():
    assert Solution().maxArea([1,8,6,2,5,4,8,3,7]) == 49

def test_two():
    assert Solution().maxArea([1, 1]) == 1

def test_plateau():
    assert Solution().maxArea([4, 3, 2, 1, 4]) == 16

def test_descending():
    assert Solution().maxArea([2, 3, 4, 5, 18, 17, 6]) == 17

def test_single_wide():
    assert Solution().maxArea([1, 2, 1]) == 2
