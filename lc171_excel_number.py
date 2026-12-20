def num(s):
    v = 0
    for c in s:
        v = v * 26 + ord(c) - 64
    return v

class S:
    titleToNumber = staticmethod(num)
