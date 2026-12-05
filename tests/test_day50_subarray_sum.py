from day50.lc560_subarray_sum import subarray_sum


def test_basic():
    assert subarray_sum([1, 1, 1], 2) == 2


def test_prefix_reuse():
    assert subarray_sum([1, 2, 3], 3) == 2


def test_no_match():
    assert subarray_sum([1], 0) == 0


def test_negatives():
    assert subarray_sum([3, 4, -7, 1, 3, 3, 1, -4], 7) == 4


def test_empty():
    assert subarray_sum([], 5) == 0
