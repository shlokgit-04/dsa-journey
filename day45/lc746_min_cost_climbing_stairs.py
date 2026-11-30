# LC 746 Min Cost Climbing Stairs
# Reach cost for a step = its own cost plus the cheaper of the two
# previous steps, since the last hop is 1 or 2. A rolling pair
# (dp[i-2], dp[i-1]) keeps it O(1) space; the answer is the cheaper of
# the final two steps, because from there one free hop reaches the top.


class Solution:
    def minCostClimbingStairs(self, cost):
        prev2, prev1 = cost[0], cost[1]
        for x in cost[2:]:
            prev2, prev1 = prev1, x + min(prev2, prev1)
        return min(prev2, prev1)
