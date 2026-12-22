# LC 804 Unique Morse Code Words - set of joined morse codes
class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        table = [".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..",
                 ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.",
                 "...", "-", "..-", "...-", ".--", "-.--", "--.."]
        return len({''.join(table[ord(c) - ord('a')] for c in w) for w in words})
