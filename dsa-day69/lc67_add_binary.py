# LC 67 Add Binary - Accepted 2224661041 (0 ms)
class Solution:
    def addBinary(self, a: str, b: str) -> str:
        return bin(int(a, 2) + int(b, 2))[2:]
