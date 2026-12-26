# LC 136 Single Number (Accepted, submission 2225282139)
class Solution:
    def singleNumber(self, nums):
        x = 0
        for n in nums:
            x ^= n
        return x
