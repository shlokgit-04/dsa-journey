# LC 21 Merge Two Sorted Lists
# sub 2227526462: Accepted 208/208, 1 ms (29.02%), 19.22 MB (31.82%)
class Solution: mergeTwoLists = lambda self, a, b: a if not b else b if not a else ListNode(a.val, self.mergeTwoLists(a.next, b)) if a.val <= b.val else ListNode(b.val, self.mergeTwoLists(a, b.next))
