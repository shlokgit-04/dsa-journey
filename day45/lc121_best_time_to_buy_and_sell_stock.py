# LC 121 Best Time to Buy and Sell Stock
# One pass with a running minimum: the best profit selling on day i is
# price[i] minus the cheapest price seen before i. Track that running
# min and the best gap together; a falling day can only lower the min,
# never raise the best profit below 0.


class Solution:
    def maxProfit(self, prices):
        best, low = 0, prices[0]
        for p in prices:
            if p - low > best:
                best = p - low
            if p < low:
                low = p
        return best
