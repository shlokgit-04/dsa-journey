import math, functools, collections, random

def run(src, globs=None):
    g = dict(globs or {}); exec(compile(src, '<s>', 'exec'), g); return g['Solution']()

s278 = """class Solution:
    def firstBadVersion(self, n):
        import bisect; return bisect.bisect_left(range(1, n + 1), True, key=isBadVersion) + 1"""
for bad, n in [(1,1),(1,10),(5,10),(10,10),(7,8),(9999,10000),(1,10000),(2134,99999),(4,5)]:
    r = run(s278, dict(isBadVersion=lambda v, b=bad: v >= b)).firstBadVersion(n)
    assert r == bad, (bad, n, r)
print("278 ok")

s344 = """class Solution:
    def reverseString(self, s):
        s[:] = s[::-1]"""
for s in [[], ['a'], ['a','b','c'], ['h','e','l','l','o'], ['H','a','n','n','a','h']]:
    o = s[:]; run(s344).reverseString(s); assert s == o[::-1]
print("344 ok")

s349 = """class Solution:
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))"""
for a, b in [([1,2,2,1],[2,2]), ([4,9,5],[9,4,9,8,4]), ([],[1]), ([1,2,3],[4,5,6])]:
    assert sorted(run(s349).intersection(a, b)) == sorted(set(a) & set(b))
print("349 ok")

s367 = """class Solution:
    def isPerfectSquare(self, num):
        import math; return math.isqrt(num) ** 2 == num"""
for n in list(range(1, 300)) + [808201, 2**31-1, 2147395600, 2147483647]:
    assert run(s367).isPerfectSquare(n) == (math.isqrt(n)**2 == n), n
print("367 ok")

s383 = """class Solution:
    def canConstruct(self, ransomNote, magazine):
        import collections; return not collections.Counter(ransomNote) - collections.Counter(magazine)"""
for a, b in [('a','b'), ('aa','aab'), ('abc','cba'), ('','x'), ('aaa','aa'), ('aabbbc','abbcabc')]:
    assert run(s383).canConstruct(a, b) == all(a.count(c) <= b.count(c) for c in set(a)), (a, b)
print("383 ok")

s412 = '''class Solution:
    def fizzBuzz(self, n):
        return ["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i) for i in range(1, n + 1)]'''
for n in [1, 3, 5, 15, 16, 30, 10000]:
    r = run(s412).fizzBuzz(n); assert len(r) == n and r[0] == "1"
    if n > 2: assert r[2] == "Fizz"
    if n > 4: assert r[4] == "Buzz"
    if n > 14: assert r[14] == "FizzBuzz"
print("412 ok")

s448 = """class Solution:
    def findDisappearedNumbers(self, nums):
        return sorted(set(range(1, len(nums) + 1)) - set(nums))"""
for _ in range(50):
    n = random.randint(1, 40); nums = random.sample(range(1, n + 1), k=random.randint(0, n))
    assert run(s448).findDisappearedNumbers(nums) == sorted(set(range(1, len(nums) + 1)) - set(nums))
print("448 ok")

s509 = """class Solution:
    def fib(self, n):
        import math; return round(((1 + math.sqrt(5)) / 2) ** n / math.sqrt(5))"""
fib = [0, 1]
for i in range(2, 31): fib.append(fib[-1] + fib[-2])
for n in range(31): assert run(s509).fib(n) == fib[n], n
print("509 ok")

s53 = """class Solution:
    def maxSubArray(self, nums):
        import functools; return functools.reduce(lambda ab, x: (max(ab[0], max(x, ab[1] + x)), max(x, ab[1] + x)), nums[1:], (nums[0], nums[0]))[0]"""
for _ in range(500):
    nums = [random.randint(-100, 100) for _ in range(random.randint(1, 30))]
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x); best = max(best, cur)
    assert run(s53).maxSubArray(nums) == best
print("53 ok")

s496 = """class Solution:
    def nextGreaterElement(self, nums1, nums2):
        return [next((nums2[j] for j in range(nums2.index(x) + 1, len(nums2)) if nums2[j] > x), -1) for x in nums1]"""
for _ in range(300):
    nums2 = random.sample(range(-100, 101), random.randint(1, 25))
    nums1 = [random.choice(nums2) for _ in range(random.randint(1, len(nums2)))]
    exp = [next((nums2[j] for j in range(nums2.index(x) + 1, len(nums2)) if nums2[j] > x), -1) for x in nums1]
    assert run(s496).nextGreaterElement(nums1, nums2) == exp
print("496 ok")
print("ALL 10 VERIFIED IN SUBMIT FORM")
