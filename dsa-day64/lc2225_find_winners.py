class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        w, l = zip(*matches)
        d = {}
        for p in l:
            d[p] = d.get(p, 0) + 1
        return [sorted(set(w) - set(l)), sorted(p for p, v in d.items() if v == 1)]
