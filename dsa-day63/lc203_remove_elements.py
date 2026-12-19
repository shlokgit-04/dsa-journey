from lc160_intersection import ListNode

def mk(vals):
    head, cur = None, None
    for v in vals:
        node = ListNode(v)
        if head is None: head = node
        else: cur.next = node
        cur = node
    return head

def read(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

def remove(head, val):
    dummy = ListNode(0)
    dummy.next = head
    cur = dummy
    while cur.next:
        if cur.next.val == val: cur.next = cur.next.next
        else: cur = cur.next
    return dummy.next

class S:
    removeElements = staticmethod(remove)
