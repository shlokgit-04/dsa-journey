# LC 14 Longest Common Prefix
# sub 2227523392: Accepted 126/126, 0 ms (100%), 19.07 MB (87.30%)
class Solution:
    def longestCommonPrefix(self, strs):
        pre = strs[0]
        for s in strs[1:]:
            while not s.startswith(pre):
                pre = pre[:-1]
                if not pre:
                    return ""
        return pre
