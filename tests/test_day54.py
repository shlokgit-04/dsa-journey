import itertools
import random
import sys

sys.path.insert(0, ".")

from day54.lc121_stock import max_profit
from day54.lc167_two_sum_ii import two_sum
from day54.lc347_top_k import top_k


def brute_profit(prices):
    return max(0, max((prices[j] - prices[i] for i in range(len(prices)) for j in range(i + 1, len(prices))), default=0))


for n in range(1, 40):
    for _ in range(30):
        prices = [random.randint(0, 100) for _ in range(n)]
        assert max_profit(prices) == brute_profit(prices), (prices, max_profit(prices))
assert max_profit([7, 1, 5, 3, 6, 4]) == 5
assert max_profit([7, 6, 4, 3, 1]) == 0
print("121 ok")

for n in range(2, 30):
    for _ in range(30):
        arr = sorted(random.randint(-50, 50) for _ in range(n))
        i, j = random.sample(range(n), 2)
        arr[i], arr[j] = arr[j], arr[i]
        arr.sort()
        target = arr[i] + arr[j]
        r = two_sum(arr, target)
        assert arr[r[0] - 1] + arr[r[1] - 1] == target, (arr, target, r)
print("167 ok")

for n in range(1, 30):
    for _ in range(20):
        nums = [random.randint(0, 5) for _ in range(n)]
        k = random.randint(1, len(set(nums)))
        got = top_k(nums, k)
        assert len(got) == k == len(set(got)), (nums, k, got)
        cnt = {}
        for x in nums:
            cnt[x] = cnt.get(x, 0) + 1
        inside = min(cnt[x] for x in got)
        outside = [c for x, c in cnt.items() if x not in got]
        assert not outside or inside >= max(outside), (nums, k, got, cnt)
assert top_k([1, 1, 1, 2, 2, 3], 2) == [1, 2]
assert top_k([1], 1) == [1]
print("347 ok")
