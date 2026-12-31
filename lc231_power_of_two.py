class Solution:
    isPowerOfTwo = lambda self, n: n > 0 and (n & (n - 1)) == 0
