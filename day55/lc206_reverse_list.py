"""LC 206 Reverse Linked List - recursive one-liner (matches the LeetCode submission)."""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def to_pylist(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def from_pylist(vals):
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


class Solution:
    def reverseList(self, head: "ListNode | None", prev: "ListNode | None" = None) -> "ListNode | None": return prev if not head else self.reverseList(head.next, type(head)(head.val, prev))
