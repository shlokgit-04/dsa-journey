from day51.lc5_longest_palindrome import longest_palindromic_substring


def test_examples():
    assert longest_palindromic_substring("babad") in ("bab", "aba")
    assert longest_palindromic_substring("cbbd") == "bb"


def test_edges():
    assert longest_palindromic_substring("") == ""
    assert longest_palindromic_substring("a") == "a"
    assert longest_palindromic_substring("aaaa") == "aaaa"
    assert longest_palindromic_substring("abacdfgdcaba") in ("aba", "aba")


def test_known():
    assert longest_palindromic_substring("forgeeksskeegfor") == "geeksskeeg"
    assert len(longest_palindromic_substring("bananas")) >= 3
