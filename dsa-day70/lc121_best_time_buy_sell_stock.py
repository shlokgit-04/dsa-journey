# LC 121 Best Time to Buy and Sell Stock (Accepted, submission 2225286451)
class Solution:
    def maxProfit(self, prices):
        return max([0] + [x - y for x, y in zip(prices[1:], __import__('itertools').accumulate(prices, min))])
