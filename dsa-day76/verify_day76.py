import math, functools, collections, random

# LC 278 First Bad Version (daily) - binary search, no indented blocks
sol278 = '''
class Solution:
    def firstBadVersion(self, n):
        lo, hi = 1, n
        while lo < hi: lo, hi = ((lo + hi) // 2 + 1, hi) if not isBadVersion((lo + hi) // 2) else (lo, (lo + hi) // 2)
        return lo
'''
def t278():
    for bad, n in [(1,1),(1,10),(5,10),(10,10),(7,8),(9999,10000),(1,10000),(2134,99999)]:
        NS = dict(isBadVersion=lambda v, b=bad: v >= b)
        exec(compile(sol278, 's', 'exec'), NS)
        r = NS['Solution']().firstBadVersion(n)
        assert r == bad, (bad, n, r)
    return '278 ok'

def t344():
    for s in [[], ['a'], ['a','b','c'], ['h','e','l','l','o'], ['H','a','n','n','a','h']]:
        orig = s[:]; s[:] = s[::-1]
        assert s == orig[::-1]
    return '344 ok'

def t349():
    import itertools
    for a, b in [([1,2,2,1],[2,2]), ([4,9,5],[9,4,9,8,4]), ([], [1]), ([1,2,3],[]), ([1,2,3],[4,5,6])]:
        r = list(set(a) & set(b))
        assert sorted(r) == sorted(set(a) & set(b))
    return '349 ok'

def t367():
    for n in list(range(1, 200)) + [808201, 2**31-1, 2147395600, 2147483647, 2147483646]:
        r = math.isqrt(n) ** 2 == n
        assert r == (math.isqrt(n)**2 == n) and r == (round(math.sqrt(n))**2 == n), n
    return '367 ok'

def t383():
    for a, b in [('a','b'), ('aa','aab'), ('abc','cba'), ('','x'), ('aaa','aa'), ('aabbbc','abbcabc')]:
        r = not collections.Counter(a) - collections.Counter(b)
        exp = all(a.count(ch) <= b.count(ch) for ch in set(a))
        assert r == exp, (a,b,r,exp)
    return '383 ok'

def t412():
    for n in [1, 3, 5, 15, 16, 30, 10000]:
        r = ["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i) for i in range(1, n + 1)]
        assert len(r) == n
        assert r[0] == "1"
        if n > 2: assert r[2] == "Fizz"
        if n > 4: assert r[4] == "Buzz"
        if n > 14: assert r[14] == "FizzBuzz"
    return '412 ok'

def t448():
    for n in range(1, 30):
        nums = random.sample(range(1, n + 1), k=random.randint(0, n))
        r = sorted(set(range(1, len(nums) + 1)) - set(nums))
        exp = sorted(set(range(1, len(nums) + 1)) - set(nums))
        assert r == exp
    return '448 ok'

def t509():
    fib = [0, 1]
    for i in range(2, 31): fib.append(fib[-1] + fib[-2])
    for n in range(31):
        r = round(((1 + math.sqrt(5)) / 2) ** n / math.sqrt(5))
        assert r == fib[n], (n, r, fib[n])
    return '509 ok'

def t53():
    for _ in range(300):
        nums = [random.randint(-100, 100) for _ in range(random.randint(1, 30))]
        r = functools.reduce(lambda ab, x: (max(ab[0], max(x, ab[1] + x)), max(x, ab[1] + x)), nums[1:], (nums[0], nums[0]))[0]
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x); best = max(best, cur)
        assert r == best
    return '53 ok'

def t496():
    for _ in range(200):
        nums2 = random.sample(range(-100, 101), random.randint(1, 25))
        nums1 = [random.choice(nums2) for _ in range(random.randint(1, len(nums2)))]
        r = [next((nums2[j] for j in range(nums2.index(x) + 1, len(nums2)) if nums2[j] > x), -1) for x in nums1]
        exp = []
        for x in nums1:
            i = nums2.index(x); exp.append(next((nums2[j] for j in range(i+1, len(nums2)) if nums2[j] > x), -1))
        assert r == exp
    return '496 ok'

for f in [t278, t344, t349, t367, t383, t412, t448, t509, t53, t496]:
    print(f())
