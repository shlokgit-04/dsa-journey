class Solution:
    reverseStr = lambda self, s, k: ''.join(s[i:i+k][::-1] + s[i+k:i+2*k] if (i//k) % 2 == 0 else s[i:i+2*k] for i in range(0, len(s), 2*k))
