def add(n):
    return 1 + (n - 1) % 9 if n else 0

class S:
    addDigits = staticmethod(add)
