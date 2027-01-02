import sys, types
sys.path.insert(0, __import__('os').path.dirname(__file__))
import one_liners_day77 as d

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

ListNode = type('ListNode', (), {'__init__': lambda s, v, n=None: setattr(s, 'val', v) or setattr(s, 'next', n)})

S = types.SimpleNamespace(**{k: getattr(d, k) for k in dir(d) if not k.startswith('_') and k not in ('TreeNode',)})

def T(name, got, want):
    print(('ok ' if got == want else 'FAIL ') + name, got, '' if got == want else f'want {want}')
    return got == want

r = [
 T('1796', S.secondHighest(None, 'dfa12321afd'), 2) and
 T('1796 b', S.secondHighest(None, 'abc1111'), -1) and
 T('1', S.twoSum(None, [2, 7, 11, 15], 9), [0, 1]) and
 T('1 b', S.twoSum(None, [3, 2, 4], 6), [1, 2]) and
 T('9', S.isPalindrome(None, 121), True) and
 T('9 b', S.isPalindrome(None, -121), False) and
 T('20', S.isValid(None, '()[]{}'), True) and
 T('20 b', S.isValid(None, '(]'), False) and
 T('121', S.maxProfit(None, [7, 1, 5, 3, 6, 4]), 5) and
 T('121 b', S.maxProfit(None, [7, 6, 4, 3, 1]), 0) and
 T('13', S.romanToInt(None, 'MCMXCIV'), 1994) and
 T('13 b', S.romanToInt(None, 'LVIII'), 58) and
 T('14', S.longestCommonPrefix(None, ['flower', 'flow', 'flight']), 'fl') and
 T('14 b', S.longestCommonPrefix(None, ['dog', 'racecar', 'car']), '') and
 T('101', S.isSymmetric(None, TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(2, TreeNode(4), TreeNode(3)))), True) and
 T('101 b', S.isSymmetric(None, TreeNode(1, TreeNode(2, None, TreeNode(3)), TreeNode(2, None, TreeNode(3)))), False),
]
h5 = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
class S2: reverseList = d.reverseList
rev = S2().reverseList(h5)
vals = []
while rev: vals.append(rev.val); rev = rev.next
r.append(T('206', vals, [5, 4, 3, 2, 1]))
r.append(T('169', S.majorityElement(None, [3, 2, 3]), 3))
r.append(T('169 b', S.majorityElement(None, [2, 2, 1, 1, 1, 2, 2]), 2))
print('ALL OK' if all(r) else 'SOME FAILED')
