# LC 383 Ransom Note
# Multiset containment: every char count in the note must fit the magazine.
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        need = __import__("collections").Counter(ransomNote)
        have = __import__("collections").Counter(magazine)
        return all(need[c] <= have[c] for c in need)
