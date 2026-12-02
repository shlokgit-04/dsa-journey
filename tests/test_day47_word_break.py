import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from day47.lc139_word_break import Solution


def test_word_break_examples():
    sol = Solution()
    assert sol.wordBreak("leetcode", ["leet", "code"]) is True
    assert sol.wordBreak("applepenapple", ["apple", "pen"]) is True
    assert sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False


def test_word_break_edges():
    sol = Solution()
    assert sol.wordBreak("", ["a"]) is True
    assert sol.wordBreak("a", []) is False
    assert sol.wordBreak("aaaaaaaab", ["a", "aaaa", "aa"]) is False
    assert sol.wordBreak("abcd", ["a", "abc", "b", "cd"]) is True
