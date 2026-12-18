class Solution:
    def isPalindrome(self, head): return (lambda v: [x.val for x in v] == [x.val for x in v][::-1])(list(__import__('itertools').takewhile(lambda n: n, __import__('itertools').accumulate(__import__('itertools').repeat(head), lambda n, _: n.next))))
