# LC 202 Happy Number
# Cycle detection via Floyd's tortoise-hare on the digit-square-sum chain.
class Solution:
    def isHappy(self, n: int) -> bool:
        def nxt(x):
            s = 0
            while x:
                d = x % 10
                s += d * d
                x //= 10
            return s
        slow, fast = n, nxt(n)
        while fast != 1 and slow != fast:
            slow = nxt(slow)
            fast = nxt(nxt(fast))
        return fast == 1
