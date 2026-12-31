MORSE = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
    ".-.", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
    "..-", "...-", ".--", "-..-", "-.--", "--..",
]


class Solution:
    uniqueMorseRepresentations = lambda self, words: len(
        {''.join(MORSE[ord(c) - 97] for c in w) for w in words}
    )
