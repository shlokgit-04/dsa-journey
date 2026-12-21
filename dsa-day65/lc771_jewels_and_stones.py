# 771. Jewels and Stones - Accepted 255/255, 0 ms beats 100.00%
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        return sum(stones.count(j) for j in jewels)
