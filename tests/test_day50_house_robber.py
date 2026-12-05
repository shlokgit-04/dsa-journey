from day50.lc198_house_robber import rob


def test_empty():
    assert rob([]) == 0


def test_example():
    assert rob([2, 7, 9, 3, 1]) == 12


def test_wrapping_trap():
    assert rob([2, 1, 1, 2]) == 4


def test_single():
    assert rob([5]) == 5


def test_peak_skip():
    assert rob([1, 3, 1]) == 3
