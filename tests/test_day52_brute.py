import random
from day52.lc91_decode_ways import num_decodings

def brute(s, i=0):
    if i == len(s):
        return 1
    if s[i] == '0':
        return 0
    total = brute(s, i + 1)
    if i + 1 < len(s) and int(s[i:i+2]) <= 26:
        total += brute(s, i + 2)
    return total

def test_brute():
    random.seed(4)
    for _ in range(20):
        s = ''.join(random.choice('0123456') for _ in range(random.randint(1, 12)))
        assert num_decodings(s) == brute(s), s
