from day48.lc680_valid_palindrome_2 import Solution


def test_plain_palindrome():
    assert Solution().validPalindrome("aba") is True


def test_one_deletion():
    assert Solution().validPalindrome("abca") is True


def test_cannot_fix():
    assert Solution().validPalindrome("abc") is False


def test_cupuu():
    assert Solution().validPalindrome("cuucu") is True


def test_eeccccbbaa():
    assert Solution().validPalindrome("eeccccbebaee") is False
