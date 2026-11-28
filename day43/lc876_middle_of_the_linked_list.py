# LC 876 Middle of the Linked List
# Slow/fast pointers: fast moves two nodes per step, slow one. When
# fast reaches the end, slow is at the middle (second middle for even
# lengths, which is what the problem asks for).


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head):
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
