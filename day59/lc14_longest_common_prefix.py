# LC 14 Longest Common Prefix (easy, string)
# https://leetcode.com/problems/longest-common-prefix/
# Submission 2217784575 - Accepted 126/126, 0 ms beats 100% (Dec 15, 2026)


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        prefix = strs[0]
        for s in strs[1:]:
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix
