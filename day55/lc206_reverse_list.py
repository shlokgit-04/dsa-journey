"""LC 206 Reverse Linked List - iterative prev/cur swap."""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head):
    prev, cur = None, head
    while cur:
        prev, cur.next, cur = cur, prev, cur.next
    return prev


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
