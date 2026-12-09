import itertools
import random
from collections import deque

from day53.lc33_search_rotated import search
from day53.lc78_subsets import subsets
from day53.lc322_coin_change import coin_change


def test_lc33_vs_linear():
    random.seed(53)
    for _ in range(300):
        n = random.randint(1, 40)
        base = sorted(random.sample(range(-50, 50), n))
        k = random.randint(0, n - 1)
        arr = base[k:] + base[:k]
        target = random.choice(arr + [999, -999])
        assert search(arr, target) == (arr.index(target) if target in arr else -1)


def test_lc78_vs_itertools():
    random.seed(78)
    for _ in range(50):
        nums = random.sample(range(-9, 9), random.randint(0, 6))
        got = sorted(tuple(s) for s in subsets(nums))
        want = sorted(itertools.chain.from_iterable(
            itertools.combinations(nums, r) for r in range(len(nums) + 1)))
        assert got == want


def test_lc322_vs_bfs():
    random.seed(322)
    for _ in range(100):
        coins = sorted(set(random.randint(1, 30) for _ in range(random.randint(1, 4))))
        amount = random.randint(0, 60)
        steps = {0: 0}
        q = deque([0])
        while q:
            a = q.popleft()
            for c in coins:
                b = a + c
                if b <= amount and b not in steps:
                    steps[b] = steps[a] + 1
                    q.append(b)
        assert coin_change(coins, amount) == steps.get(amount, -1)
