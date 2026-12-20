# LC 345 Reverse Vowels of a String
class Solution:
    def reverseVowels(self, s: str) -> str:
        v = set('aeiouAEIOU')
        chars = list(s); i, j = 0, len(chars) - 1
        while i < j:
            if chars[i] not in v: i += 1
            elif chars[j] not in v: j -= 1
            else:
                chars[i], chars[j] = chars[j], chars[i]
                i += 1; j -= 1
        return ''.join(chars)
