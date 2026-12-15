# Day 59 (Tue Dec 15, 2026) - 10 problems, all submitted on leetcode.com (lu_cifer) and Accepted
import os
from collections import defaultdict

# LC 217 Contains Duplicate (easy, hashing)
class S217:
    def containsDuplicate(self, nums):
        return len(set(nums)) != len(nums)

# LC 66 Plus One (easy, array)
class S66:
    def plusOne(self, digits):
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits

# LC 349 Intersection of Two Arrays (easy, hashing)
class S349:
    def intersection(self, nums1, nums2):
        return list(set(nums1) & set(nums2))

# LC 58 Length of Last Word (easy, string)
class S58:
    def lengthOfLastWord(self, s):
        words = s.split()
        return len(words[-1]) if words else 0

# LC 67 Add Binary (easy, math/bit)
class S67:
    def addBinary(self, a, b):
        return bin(int(a, 2) + int(b, 2))[2:]

# LC 27 Remove Element (easy, two pointers)
class S27:
    def removeElement(self, nums, val):
        k = 0
        for x in nums:
            if x != val:
                nums[k] = x
                k += 1
        return k

# LC 14 Longest Common Prefix (easy, string)
class S14:
    def longestCommonPrefix(self, strs):
        return os.path.commonprefix(strs)

# LC 412 Fizz Buzz (easy)
class S412:
    def fizzBuzz(self, n):
        return ["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i) for i in range(1, n + 1)]

# LC 118 Pascal's Triangle (easy)
class S118:
    def generate(self, numRows):
        rows = []
        for i in range(numRows):
            rows.append([1] * (i + 1))
            for j in range(1, i):
                rows[i][j] = rows[i - 1][j - 1] + rows[i - 1][j]
        return rows

# LC 119 Pascal's Triangle II (easy, DP, O(k) space)
class S119:
    getRow = lambda self, rowIndex: [__import__("math").comb(rowIndex, j) for j in range(rowIndex + 1)]
