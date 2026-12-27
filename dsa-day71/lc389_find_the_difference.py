# LC 389 Find the Difference
# Sum of char codes: the added char is the residue.
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        return chr(sum(map(ord, t)) - sum(map(ord, s)))
