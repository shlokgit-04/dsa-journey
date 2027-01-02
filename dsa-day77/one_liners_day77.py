# Day 77 one-liners, Sat 2 Jan 2027 (all Accepted on leetcode)
# daily: 1796 second largest digit in a string
# order as submitted: 1796, 1, 9, 20, 121, 13, 14, 101, 206, 169
# submission ids: 2230451904, 2230452636, 2230453678, 2230454593, 2230455724,
#                 2230456664, 2230457708, 2230460022, 2230460738, 2230461635

# 1796 Second Largest Digit in a String (3 ms beats 61.28%)
secondHighest = lambda self, s: (lambda d: int(d[-2]) if len(d) >= 2 else -1)(
    sorted({int(c) for c in s if c.isdigit()}, reverse=True))

# 1 Two Sum (1 ms beats 68.67%)
twoSum = lambda self, nums, target: next(
    [i, j] for i in range(len(nums)) for j in range(i + 1, len(nums))
    if nums[i] + nums[j] == target)

# 9 Palindrome Number (10 ms beats 88.67%)
isPalindrome = lambda self, x: (s := str(x)) == s[::-1]

# 20 Valid Parentheses (0 ms beats 100.00%)
def isValid(self, s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for c in s:
        if c in '([{':
            stack.append(c)
        elif not stack or stack.pop() != pairs[c]:
            return False
    return not stack

# 121 Best Time to Buy and Sell Stock (71 ms beats 13.89%)
maxProfit = lambda self, prices: max(
    [0] + [p - m for p, m in zip(prices[1:], __import__('itertools').accumulate(prices, min))])

# 13 Roman to Integer (8 ms beats 50.44%)
romanToInt = lambda self, s: (lambda D: sum(
    -D[a] if D[a] < D[b] else D[a] for a, b in zip(s, s[1:])) + D[s[-1]])(
    {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000})

# 14 Longest Common Prefix (0 ms beats 100.00%)
def longestCommonPrefix(self, strs):
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
    return prefix

# 101 Symmetric Tree (1 ms beats 18.05%)
isSymmetric = lambda self, root: (m := lambda a, b: (not a and not b) or (
    bool(a and b) and a.val == b.val and m(a.left, b.right) and m(a.right, b.left))
    )(root.left, root.right)

# 206 Reverse Linked List (0 ms beats 100.00%)
reverseList = lambda self, head, prev=None: prev if not head else self.reverseList(
    head.next, type(head)(head.val, prev))

# 169 Majority Element (26 ms beats 16.15%)
majorityElement = lambda self, nums: __import__('functools').reduce(
    lambda a, n: (n, 1) if a[1] == 0 else (a[0], a[1] + (1 if n == a[0] else -1)),
    nums, (None, 0))[0]
