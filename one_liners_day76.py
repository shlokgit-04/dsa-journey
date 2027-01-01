# Day 76 one-liners, Fri 1 Jan 2027 (all 10 Accepted on leetcode)
# daily: 278 first bad version; runtime/beats read on each own submission page

s278 = """class Solution:
    def firstBadVersion(self, n):
        import bisect; return bisect.bisect_left(range(1, n + 1), True, key=isBadVersion) + 1"""
  # lc 278 first bad version (daily)

s344 = """class Solution:
    def reverseString(self, s):
        s[:] = s[::-1]"""
  # lc 344 reverse string

s349 = """class Solution:
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))"""
  # lc 349 intersection of two arrays

s367 = """class Solution:
    def isPerfectSquare(self, num):
        import math; return math.isqrt(num) ** 2 == num"""
  # lc 367 valid perfect square

s383 = """class Solution:
    def canConstruct(self, ransomNote, magazine):
        import collections; return not collections.Counter(ransomNote) - collections.Counter(magazine)"""
  # lc 383 ransom note

s412 = '''class Solution:
    def fizzBuzz(self, n):
        return ["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i) for i in range(1, n + 1)]'''
  # lc 412 fizz buzz

s448 = """class Solution:
    def findDisappearedNumbers(self, nums):
        return (m := [nums.__setitem__(abs(n) - 1, -abs(nums[abs(n) - 1])) for n in nums]) and [i + 1 for i, v in enumerate(nums) if v > 0]"""
  # lc 448 find all numbers disappeared in an array

s496 = """class Solution:
    def nextGreaterElement(self, nums1, nums2):
        return [next((nums2[j] for j in range(nums2.index(x) + 1, len(nums2)) if nums2[j] > x), -1) for x in nums1]"""
  # lc 496 next greater element i

s509 = """class Solution:
    def fib(self, n):
        import math; return round(((1 + math.sqrt(5)) / 2) ** n / math.sqrt(5))"""
  # lc 509 fibonacci number

s53 = """class Solution:
    def maxSubArray(self, nums):
        import functools; return functools.reduce(lambda ab, x: (max(ab[0], max(x, ab[1] + x)), max(x, ab[1] + x)), nums[1:], (nums[0], nums[0]))[0]"""
  # lc 53 maximum subarray
