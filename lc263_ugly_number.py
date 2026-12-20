def ugly(n):
    for p in (2, 3, 5):
        while n and n % p == 0:
            n //= p
    return n == 1

class S:
    isUgly = staticmethod(ugly)
