# 1952. Three Divisors - Dec 23, 2026 (Accepted: 2223413287)
class Solution:
    def isThree(self, n: int) -> bool:
        divs = 0
        for i in range(1, n + 1):
            if n % i == 0:
                divs += 1
        return divs == 3
