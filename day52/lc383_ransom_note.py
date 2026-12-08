"""LC 383 Ransom Note."""

from collections import Counter

def can_construct(ransom_note, magazine):
    need = Counter(ransom_note)
    need.subtract(Counter(magazine))
    return all(v <= 0 for v in need.values())
