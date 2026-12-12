"""LC 125 Valid Palindrome (two pointers, Day 56, Sat Dec 12 2026)."""
def valid_palindrome(s: str) -> bool:
    a = [c.lower() for c in s if c.isalnum()]
    return a == a[::-1]
