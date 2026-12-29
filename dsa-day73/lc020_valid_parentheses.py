# LC 20 Valid Parentheses
# sub 2227524090: Accepted 103/103, 1 ms (52.12%), 19.32 MB (5.22%)
class Solution:
    def isValid(self, s):
        pairs = {')': '(', ']': '[', '}': '{'}
        st = []
        for c in s:
            if c in pairs:
                if not st or st.pop() != pairs[c]:
                    return False
            else:
                st.append(c)
        return not st
