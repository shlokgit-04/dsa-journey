# Day 74 one-liners (all Accepted)
from math import comb
from functools import reduce
kthDistinct   = lambda self, arr, k: next((s for s in arr if arr.count(s) == 1 for _ in [k]), '')  # 2053
palindrome    = lambda self, x: str(x) == str(x)[::-1]                                            # 9
addBinary     = lambda self, a, b: bin(int(a, 2) + int(b, 2))[2:]                                 # 67
titleToNumber = lambda self, s: reduce(lambda v, c: v * 26 + ord(c) - 64, s, 0)                   # 171
trailingZeroes= lambda self, n: 0 if n < 5 else n // 5 + self.trailingZeroes(n // 5)              # 172
reverseBits   = lambda self, n: int(format(n, '032b')[::-1], 2)                                   # 190
addDigits     = lambda self, n: 0 if n == 0 else 1 + (n - 1) % 9                                  # 258
generate      = lambda self, numRows: [[comb(i, j) for j in range(i + 1)] for i in range(numRows)]# 118
getRow        = lambda self, rowIndex: [comb(rowIndex, j) for j in range(rowIndex + 1)]           # 119
reverseWords  = lambda self, s: ' '.join(reversed(s.split()))                                     # 151
