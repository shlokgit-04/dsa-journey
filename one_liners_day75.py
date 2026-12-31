# Day 75 one-liners (all Accepted)
from collections import Counter
from functools import reduce
from itertools import zip_longest

MORSE = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---",".-.",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]

findCenter      = lambda self, edges: edges[0][0] if edges[0][0] in edges[1] else edges[0][1]      # 1791 daily
addStrings      = (lambda num1, num2: [d := 0, 0][0] or '')  # replaced below
def _addStrings(num1, num2):
    carry = 0
    out = []
    for a, b in zip_longest(num1[::-1], num2[::-1], fillvalue='0'):
        total = int(a) + int(b) + carry
        out.append(str(total % 10))
        carry = total // 10
    if carry:
        out.append(str(carry))
    return ''.join(reversed(out))
addStrings      = lambda self, num1, num2: _addStrings(num1, num2)  # 415
longestPalindrome = lambda self, s: sum(c // 2 * 2 for c in Counter(s).values()) + (1 if any(c % 2 for c in Counter(s).values()) else 0)             # 409
repeatedSubstringPattern = lambda self, s: s in (s + s)[1:-1]                                                       # 459
reverseWords    = lambda self, s: ' '.join(w[::-1] for w in s.split())                                              # 557
judgeCircle     = lambda self, moves: Counter(moves)['U'] == Counter(moves)['D'] and Counter(moves)['L'] == Counter(moves)['R']  # 657
uniqueMorseRepresentations = lambda self, words: len({''.join(MORSE[ord(c) - 97] for c in w) for w in words})       # 804
hammingWeight   = lambda self, n: bin(n).count('1')  # 191 (submitted as the Brian Kernighan while-loop version, lc191 file)
isPowerOfTwo    = lambda self, n: n > 0 and (n & (n - 1)) == 0                                                      # 231
isPowerOfFour   = lambda self, n: n > 0 and n & (n - 1) == 0 and n & 0x55555555 == n                                # 342
