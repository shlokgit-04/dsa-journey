from collections import Counter


class Solution:
    judgeCircle = lambda self, moves: (
        Counter(moves)['U'] == Counter(moves)['D']
        and Counter(moves)['L'] == Counter(moves)['R']
    )
