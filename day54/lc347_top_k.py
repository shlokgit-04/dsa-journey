"""LC 347 Top K Frequent Elements (Counter + bucket by frequency)."""
from collections import Counter


def top_k(nums, k):
    cnt = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for n, c in cnt.items():
        buckets[c].append(n)
    out = []
    for c in range(len(buckets) - 1, 0, -1):
        for n in buckets[c]:
            out.append(n)
            if len(out) == k:
                return out
    return out
