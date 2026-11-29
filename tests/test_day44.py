import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day44.lc278_first_bad_version import Solution as BadVersion, BAD_VERSION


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

