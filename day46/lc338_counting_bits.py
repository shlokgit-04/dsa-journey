# LC 338 Counting Bits
# Population count of i is count of i // 2 plus i % 2 (i >> 1 and i & 1).
# Build the answer bottom-up so every smaller index is already known:
# bits[i] = bits[i >> 1] + (i & 1). Linear in n, one array.


class Solution:
    def countBits(self, n):
        bits = [0] * (n + 1)
        for i in range(1, n + 1):
            bits[i] = bits[i >> 1] + (i & 1)
        return bits
