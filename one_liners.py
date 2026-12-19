import itertools, functools
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

class ListNode:
    def __init__(self, val=0, nxt=None):
        self.val, self.next = val, nxt

def T(v, l=None, r=None): return TreeNode(v, l, r)
def L(vals):
    head = cur = None
    for v in vals:
        n_ = ListNode(v)
        if head is None: head = n_
        else: cur.next = n_
        cur = n_
    return head
def Lread(h):
    out = []
    while h: out.append(h.val); h = h.next
    return out

W = lambda s: itertools.takewhile(bool, itertools.accumulate(itertools.repeat(0, 31001), lambda acc, _: acc.next if acc else acc, initial=s))

class S144: preorderTraversal = lambda self, root: [] if not root else [root.val] + self.preorderTraversal(root.left) + self.preorderTraversal(root.right)
class S145: postorderTraversal = lambda self, root: [] if not root else self.postorderTraversal(root.left) + self.postorderTraversal(root.right) + [root.val]
class S160: getIntersectionNode = lambda self, a, b: (lambda W_: (lambda A: next((q for q in W_(b) if id(q) in A), None))({id(p): p for p in W_(a)}))(lambda s: itertools.takewhile(bool, itertools.accumulate(itertools.repeat(0, 31001), lambda acc, _: acc.next if acc else acc, initial=s)))
class S168: convertToTitle = lambda self, n: '' if n == 0 else self.convertToTitle((n - 1) // 26) + chr(65 + (n - 1) % 26)
class S171: titleToNumber = lambda self, s: functools.reduce(lambda v, c: v * 26 + ord(c) - 64, s, 0)
class S190: reverseBits = lambda self, n: int(format(n, '032b')[::-1], 2)
class S203: removeElements = lambda self, head, v: (lambda d, W_: (lambda last: (setattr(last, 'next', None), d.next)[1])(functools.reduce(lambda a, b: (setattr(a, 'next', b), b)[1], [p for p in W_(head) if p.val != v], d)))(ListNode(), lambda s: itertools.takewhile(bool, itertools.accumulate(itertools.repeat(0, 10001), lambda acc, _: acc.next if acc else acc, initial=s)))
class S225:
    __init__ = lambda self: setattr(self, 'q', deque())
    push = lambda self, x: [self.q.append(x), [self.q.append(self.q.popleft()) for _ in range(len(self.q) - 1)]][0]
    pop = lambda self: self.q.popleft()
    top = lambda self: self.q[0]
    empty = lambda self: len(self.q) == 0
class S258: addDigits = lambda self, n: 0 if n == 0 else 1 + (n - 1) % 9
class S263: isUgly = lambda self, n: True if n == 1 else (False if n < 2 or (n % 2 and n % 3 and n % 5) else self.isUgly(next(n // p for p in (2, 3, 5) if n % p == 0)))

checks = []
root = T(1, T(2, T(4), T(5)), T(3, T(6), T(7)))
checks.append(('144a', S144().preorderTraversal(root), [1,2,4,5,3,6,7]))
checks.append(('144b', S144().preorderTraversal(None), []))
checks.append(('145a', S145().postorderTraversal(root), [4,5,2,6,7,3,1]))
checks.append(('145b', S145().postorderTraversal(None), []))
shared = L([8,4,5])
a = L([4,1]); a.next.next = shared
b = L([5,0,1]); b.next.next.next = shared
checks.append(('160a', S160().getIntersectionNode(a, b) is shared, True))
checks.append(('160b', S160().getIntersectionNode(L([3,2,4]), L([2,6,4])), None))
checks.append(('160c', S160().getIntersectionNode(L([1,2,3]), None), None))
checks.append(('160d', S160().getIntersectionNode(None, L([1])), None))
for inp, want in [(1,'A'),(2,'B'),(26,'Z'),(27,'AA'),(28,'AB'),(52,'AZ'),(701,'ZY'),(702,'ZZ'),(703,'AAA'),(2147483647,'FXSHRXW')]:
    checks.append((f'168-{inp}', S168().convertToTitle(inp), want))
for inp, want in [('A',1),('B',2),('Z',26),('AA',27),('AB',28),('ZY',701),('FXSHRXW',2147483647)]:
    checks.append((f'171-{inp}', S171().titleToNumber(inp), want))
checks.append(('190a', S190().reverseBits(43261596), 964176192))
checks.append(('190b', S190().reverseBits(0), 0))
checks.append(('190c', S190().reverseBits(1), 1 << 31))
checks.append(('190d', S190().reverseBits(0xFFFFFFFF), 0xFFFFFFFF))
checks.append(('203a', Lread(S203().removeElements(L([1,2,6,3,4,5,6]), 6)), [1,2,3,4,5]))
checks.append(('203b', Lread(S203().removeElements(None, 1)), []))
checks.append(('203c', Lread(S203().removeElements(L([7,7,7,7]), 7)), []))
checks.append(('203d', Lread(S203().removeElements(L([1,2,2,1]), 2)), [1,1]))
st = S225(); st.push(1); st.push(2)
checks.append(('225a', st.top(), 2))
checks.append(('225b', st.pop(), 2))
checks.append(('225c', st.empty(), False))
st.pop(); checks.append(('225d', st.empty(), True))
st2 = S225(); st2.push(42); checks.append(('225e', st2.pop(), 42)); checks.append(('225f', st2.empty(), True))
for inp, want in [(0,0),(1,1),(9,9),(10,1),(38,2),(199,1)]:
    checks.append((f'258-{inp}', S258().addDigits(inp), want))
def naive258(n): return n if n < 10 else naive258(sum(int(d) for d in str(n)))
for n_ in range(0, 500):
    assert S258().addDigits(n_) == naive258(n_), f'258 mismatch {n_}'
for inp, want in [(6,True),(1,True),(14,False),(8,True),(7,False),(30,True),(0,False),(-3,False),(180,True),(3600,True),(2,True),(100,True),(70,False)]:
    checks.append((f'263-{inp}', S263().isUgly(inp), want))

fails = 0
for name, got, want in checks:
    if got != want:
        print(f'FAIL {name}: got {got!r} want {want!r}'); fails += 1
print(f'{len(checks)-fails}/{len(checks)} pass' + (' + 500 brute-force 258 OK' if fails == 0 else ''))
