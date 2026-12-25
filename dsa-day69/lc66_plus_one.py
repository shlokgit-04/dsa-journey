# LC 66 Plus One - Accepted 2224660629 (0 ms)
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        return [int(c) for c in str(int(''.join(map(str, digits))) + 1)]
