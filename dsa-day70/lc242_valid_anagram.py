# LC 242 Valid Anagram (Accepted, submission 2225283121)
class Solution:
    def isAnagram(self, s, t):
        return sorted(s) == sorted(t)
