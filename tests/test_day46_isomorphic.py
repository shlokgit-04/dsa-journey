import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day46.lc205_isomorphic_strings import Solution


def test_205_isomorphic():
    sol = Solution()
    assert sol.isIsomorphic("egg", "add") is True
    assert sol.isIsomorphic("foo", "bar") is False
    assert sol.isIsomorphic("paper", "title") is True
    assert sol.isIsomorphic("badc", "baba") is False
    assert sol.isIsomorphic("a", "z") is True
    assert sol.isIsomorphic("", "") is True
    assert sol.isIsomorphic("ab", "aa") is False
