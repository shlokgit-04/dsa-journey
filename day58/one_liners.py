"""Day 58 one-liner forms (the exact strings pasted into LeetCode)."""
S1 = "class Solution: twoSum = lambda self, nums, target: (lambda f: next(([i, f[target - n]] for i, n in enumerate(nums) if target - n in f and f[target - n] != i), None))({v: k for k, v in enumerate(nums)})"
S35 = "class Solution: searchInsert = lambda self, nums, target: __import__('bisect').bisect_left(nums, target)"
S88 = "class Solution: merge = lambda self, nums1, m, nums2, n: (nums1.__setitem__(slice(m, None), nums2), nums1.sort())[0]"

if __name__ == "__main__":
    from day58.lc1_two_sum import two_sum
    from day58.lc35_search_insert import search_insert
    from day58.lc88_merge_sorted import merge

    # LC 1: exec the one-liner and cross-check against the readable version
    ns = {}
    exec(S1, ns)
    one = ns["Solution"]()
    import random
    for _ in range(500):
        a = [random.randint(-10**9, 10**9) for _ in range(random.randint(2, 200))]
        i = random.randrange(len(a))
        js = [j for j in range(len(a)) if j != i and a[j] == a[i]]
        j = random.choice([k for k in range(len(a)) if k != i])
        want = two_sum(a, a[i] + a[j]) or ([j, i] if two_sum(a, a[i] + a[j]) else None)
        got = one.twoSum(a[:], a[i] + a[j])
        assert got and a[got[0]] + a[got[1]] == a[i] + a[j], (a, a[i] + a[j], got)
    # LC 35
    ns2 = {}
    exec(S35, ns2)
    one35 = ns2["Solution"]()
    for _ in range(500):
        a = sorted(random.sample(range(-100, 100), random.randint(1, 30)))
        t = random.randint(-101, 101)
        assert one35.searchInsert(a, t) == search_insert(a, t)
    # LC 88
    ns3 = {}
    exec(S88, ns3)
    one88 = ns3["Solution"]()
    for _ in range(500):
        m, n = random.randint(0, 30), random.randint(0, 30)
        a1 = sorted(random.randint(-50, 50) for _ in range(m)) + [0] * n
        a2 = sorted(random.randint(-50, 50) for _ in range(n))
        want = sorted(a1[:m] + a2)
        got = a1[:m] + [0] * n
        one88.merge(got, m, a2[:], n)
        assert got == want, (got, want)
    print("one-liners ok 1 35 88")
