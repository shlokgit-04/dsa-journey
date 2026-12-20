class Solution:
    def vowelStrings(self, words: list[str], queries: list[list[int]]) -> list[int]:
        vowels = set("aeiou")
        pre = [0]
        for w in words:
            pre.append(pre[-1] + (1 if w[0] in vowels and w[-1] in vowels else 0))
        return [pre[r + 1] - pre[l] for l, r in queries]
