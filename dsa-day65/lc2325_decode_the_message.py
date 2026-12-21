# 2325. Decode the Message - Accepted 69/69, 1 ms beats 90.56%
class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        m = {}
        for c in key:
            if c != ' ' and c not in m:
                m[c] = chr(97 + len(m))
        return ''.join(m.get(c, ' ') for c in message)
