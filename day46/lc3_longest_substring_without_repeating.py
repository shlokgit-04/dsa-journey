# LC 3 Longest Substring Without Repeating Characters
# Sliding window over the right edge: keep the last index seen for each
# char. When the incoming char was seen at or after the window's start,
# slide the start just past it. Window length is i - start + 1; track the
# max. One pass, O(n) time and O(min(n, alphabet)) space.


class Solution:
    def lengthOfLongestSubstring(self, s):
        last, start, best = {}, 0, 0
        for i, ch in enumerate(s):
            if ch in last and last[ch] >= start:
                start = last[ch] + 1
            last[ch] = i
            if i - start + 1 > best:
                best = i - start + 1
        return best
