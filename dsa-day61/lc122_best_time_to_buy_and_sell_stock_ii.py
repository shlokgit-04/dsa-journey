# LC 122. Best Time to Buy and Sell Stock II (Medium) - fresh solve
# Verdict (read on the submission page): Accepted 203/203
# Submission 2219266377 - Dec 17 2026 21:27 IST - lu_cifer
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/submissions/2219266377/
class Solution: maxProfit = lambda self, prices: sum(b-a for a,b in zip(prices, prices[1:]) if b>a)
