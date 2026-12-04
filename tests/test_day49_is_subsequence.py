from day49.lc392_is_subsequence import Solution

def test_plain():
    assert Solution().isSubsequence("abc", "ahbgdc") is True

def test_absent():
    assert Solution().isSubsequence("axc", "ahbgdc") is False

def test_empty_s():
    assert Solution().isSubsequence("", "ahbgdc") is True

def test_single():
    assert Solution().isSubsequence("a", "a") is True

def test_repeats():
    assert Solution().isSubsequence("aab", "abab") is True
