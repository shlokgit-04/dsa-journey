"""LC 121 Best Time to Buy and Sell Stock (one pass, track min price so far)."""


def max_profit(prices):
    best = 0
    lo = float("inf")
    for p in prices:
        best = max(best, p - lo)
        lo = min(lo, p)
    return best
