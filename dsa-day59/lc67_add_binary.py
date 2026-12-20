# LC 67 Add Binary (easy, math/bit)
# https://leetcode.com/problems/add-binary/
# Submission 2217782830 - Accepted, 0 ms (Dec 15, 2026)


class Solution:
    def addBinary(self, a: str, b: str) -> str:
        return bin(int(a, 2) + int(b, 2))[2:]
