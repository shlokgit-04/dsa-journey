import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day44.lc278_first_bad_version import Solution as BadVersion, BAD_VERSION
from day44.lc153_find_minimum_in_rotated_sorted_array import Solution as FindMin
from day44.lc290_word_pattern import Solution as WordPattern
from day44.lc389_find_the_difference import Solution as FindDiff
from day44.lc152_maximum_product_subarray import Solution as MaxProduct


def test_278_first_bad_version():
    sol = BadVersion()
    assert BAD_VERSION == 4
    assert sol.firstBadVersion(5) == 4
    assert sol.firstBadVersion(4) == 4
    # Binary search must still land on the right version in a huge range.
    assert sol.firstBadVersion(2126753390) == 4
    # First version itself is bad.
    import day44.lc278_first_bad_version as mod
    mod.BAD_VERSION = 1
    try:
        assert sol.firstBadVersion(3) == 1
    finally:
        mod.BAD_VERSION = 4

def test_153_find_minimum():
    sol = FindMin()
    assert sol.findMin([3, 4, 5, 1, 2]) == 1
    assert sol.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert sol.findMin([11, 13, 15, 17]) == 11
    assert sol.findMin([2, 1]) == 1
    assert sol.findMin([1]) == 1
    # No rotation at all.
    assert sol.findMin([1, 2, 3, 4, 5]) == 1
    # Rotation point at the very end of the array.
    assert sol.findMin([5, 1, 2, 3, 4]) == 1
    # Rotation point right at the start.
    assert sol.findMin([3, 1, 2]) == 1

def test_290_word_pattern():
    sol = WordPattern()
    assert sol.wordPattern("abba", "dog cat cat dog") is True
    assert sol.wordPattern("abba", "dog cat cat fish") is False
    assert sol.wordPattern("aaaa", "dog cat cat dog") is False
    assert sol.wordPattern("abba", "dog dog dog dog") is False
    assert sol.wordPattern("abc", "dog cat") is False
    assert sol.wordPattern("a", "dog") is True
    assert sol.wordPattern("abba", "dog cat cat dog fish") is False

def test_389_find_the_difference():
    sol = FindDiff()
    assert sol.findTheDifference("abcd", "abcde") == "e"
    assert sol.findTheDifference("", "y") == "y"
    assert sol.findTheDifference("a", "aa") == "a"
    assert sol.findTheDifference("ae", "aea") == "a"
    # Extra char repeats: the subtraction picks the right count anyway.
    assert sol.findTheDifference("aabb", "aabbb") == "b"

def test_152_maximum_product_subarray():
    sol = MaxProduct()
    assert sol.maxProduct([2, 3, -2, 4]) == 6
    assert sol.maxProduct([-2, 0, -1]) == 0
    assert sol.maxProduct([-2]) == -2
    # All negatives: even count pairs up, odd count keeps a negative best.
    assert sol.maxProduct([-2, -3, -4]) == 12
    assert sol.maxProduct([-2, -3]) == 6
    assert sol.maxProduct([0, 2]) == 2
    assert sol.maxProduct([3, -1, 4]) == 4
    assert sol.maxProduct([2, -5, -2, -4, 3]) == 24

