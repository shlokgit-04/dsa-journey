# LC 9 Palindrome Number - Accepted 2224658724 (16 ms)
class Solution:
    def isPalindrome(self, x: int) -> bool:
        return str(x) == str(x)[::-1]
