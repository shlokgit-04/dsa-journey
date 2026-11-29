# LC 389 Find the Difference
# Counter subtraction: t has one extra char, so Counter(t) minus
# Counter(s) leaves exactly one entry; popitem() reads it out.


from collections import Counter


class Solution:
    def findTheDifference(self, s, t):
        return (Counter(t) - Counter(s)).popitem()[0]
