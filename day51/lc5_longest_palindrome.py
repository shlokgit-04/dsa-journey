"""LC 5 Longest Palindromic Substring."""


def longest_palindromic_substring(s):
    """Expand around every center (2n-1 of them), keep the widest hit."""
    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    best = ""
    for i in range(len(s)):
        for candidate in (expand(i, i), expand(i, i + 1)):
            if len(candidate) > len(best):
                best = candidate
    return best
