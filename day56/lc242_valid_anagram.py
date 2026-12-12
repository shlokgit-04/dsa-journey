"""LC 242 Valid Anagram (hashing, Day 56, Sat Dec 12 2026)."""
from collections import Counter
def valid_anagram(a: str, b: str) -> bool:
    return Counter(a) == Counter(b)
