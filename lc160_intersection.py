class ListNode:
    def __init__(self, x):
        self.val, self.next = x, None

def mk(vals, skip=0):
    head, cur = None, None
    for v in vals:
        node = ListNode(v)
        if head is None: head = node
        else: cur.next = node
        cur = node
    return head

def intersection(a, b):
    if a is None or b is None: return None
    p, q = a, b
    while p is not q:
        p = p.next if p else b
        q = q.next if q else a
    return p

class S:
    getIntersectionNode = staticmethod(intersection)
