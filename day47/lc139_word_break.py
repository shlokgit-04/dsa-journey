class Solution:
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        reachable = [False] * (len(s) + 1)
        reachable[0] = True
        for i in range(1, len(s) + 1):
            for j in range(i):
                if reachable[j] and s[j:i] in words:
                    reachable[i] = True
                    break
        return reachable[-1]
