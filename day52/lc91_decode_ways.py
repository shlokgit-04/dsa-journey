"""LC 91 Decode Ways (DP over positions, one pass, O(1) space)."""

def num_decodings(s):
    prev2, prev1 = 1, 1  # ways to decode s[:i-2], s[:i-1]
    if not s or s[0] == '0':
        return 0
    for i in range(1, len(s)):
        cur = 0
        if s[i] != '0':
            cur += prev1
        if 10 <= int(s[i-1:i+1]) <= 26:
            cur += prev2
        prev2, prev1 = prev1, cur
    return prev1
