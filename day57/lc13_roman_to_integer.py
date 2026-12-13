"""LC 13 Roman to Integer (Easy) — day 57, strings / hashing.

Walk the numeral once: a symbol is subtracted only when it is smaller
than the symbol that follows it.
One-liner form: sum of all symbols minus twice each symbol smaller than
its successor.
"""
ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


def roman_to_int(s: str) -> int:
    total = 0
    for i, c in enumerate(s):
        if i + 1 < len(s) and ROMAN[c] < ROMAN[s[i + 1]]:
            total -= ROMAN[c]
        else:
            total += ROMAN[c]
    return total
