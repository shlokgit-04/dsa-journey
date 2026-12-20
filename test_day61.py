"""Day 61 local checks: every dsa-day61 solution against LeetCode example cases."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "dsa-day61")

def load(fname):
    ns = {}
    exec(open(os.path.join(D, fname)).read(), ns)
    return ns["Solution"]

class ListNode:
    def __init__(self, v, n=None): self.val, self.next = v, n
def mk(vals):
    dummy = ListNode(0); cur = dummy
    for v in vals: cur.next = ListNode(v); cur = cur.next
    return dummy.next
def ls(n):
    out = []
    while n: out.append(n.val); n = n.next
    return out
class TreeNode:
    def __init__(self, v, l=None, r=None): self.val, self.left, self.right = v, l, r
def mkt(arr):
    from collections import deque
    if not arr: return None
    it = iter(arr); root = TreeNode(next(it)); q = deque([root])
    while q:
        node = q.popleft()
        try: v = next(it)
        except StopIteration: break
        if v is not None: node.left = TreeNode(v); q.append(node.left)
        try: v = next(it)
        except StopIteration: break
        if v is not None: node.right = TreeNode(v); q.append(node.right)
    return root

FILES = {
    "83": "lc83_remove_duplicates_from_sorted_list.py",
    "104": "lc104_maximum_depth_of_binary_tree.py",
    "122": "lc122_best_time_to_buy_and_sell_stock_ii.py",
    "459": "lc459_repeated_substring_pattern.py",
    "605": "lc605_can_place_flowers.py",
    "557": "lc557_reverse_words_in_a_string_iii.py",
    "415": "lc415_add_strings.py",
    "1342": "lc1342_number_of_steps_to_reduce_a_number_to_zero.py",
    "1512": "lc1512_number_of_good_pairs.py",
    "1748": "lc1748_sum_of_unique_elements.py",
}
S = {k: load(v) for k, v in FILES.items()}

CASES = [
    ("83", lambda: [ls(S["83"]().deleteDuplicates(mk([1,1,2]))) == [1,2],
                    ls(S["83"]().deleteDuplicates(mk([1,1,2,3,3]))) == [1,2,3],
                    ls(S["83"]().deleteDuplicates(mk([]))) == []]),
    ("104", lambda: [S["104"]().maxDepth(mkt([3,9,20,None,None,15,7])) == 3,
                     S["104"]().maxDepth(mkt([1,None,2])) == 2,
                     S["104"]().maxDepth(mkt([])) == 0]),
    ("122", lambda: [S["122"]().maxProfit([7,1,5,3,6,4]) == 7,
                     S["122"]().maxProfit([1,2,3,4,5]) == 4,
                     S["122"]().maxProfit([7,6,4,3,1]) == 0]),
    ("459", lambda: [S["459"]().repeatedSubstringPattern("abab") is True,
                     S["459"]().repeatedSubstringPattern("aba") is False,
                     S["459"]().repeatedSubstringPattern("abcabcabcabc") is True]),
    ("605", lambda: [S["605"]().canPlaceFlowers([1,0,0,0,1], 1) is True,
                     S["605"]().canPlaceFlowers([1,0,0,0,1], 2) is False,
                     S["605"]().canPlaceFlowers([0], 1) is True]),
    ("557", lambda: [S["557"]().reverseWords("Let's take LeetCode contest") == "s'teL ekat edoCteeL tsetnoc"]),
    ("415", lambda: [S["415"]().addStrings("11", "123") == "134",
                     S["415"]().addStrings("456", "77") == "533",
                     S["415"]().addStrings("0", "0") == "0",
                     S["415"]().addStrings("999", "1") == "1000"]),
    ("1342", lambda: [S["1342"]().numberOfSteps(14) == 6, S["1342"]().numberOfSteps(8) == 4,
                      S["1342"]().numberOfSteps(0) == 0]),
    ("1512", lambda: [S["1512"]().numIdenticalPairs([1,2,3,1,1,3]) == 4,
                      S["1512"]().numIdenticalPairs([1,1,1,1]) == 6,
                      S["1512"]().numIdenticalPairs([1,2,3]) == 0]),
    ("1748", lambda: [S["1748"]().sumOfUnique([1,2,3,2]) == 4,
                      S["1748"]().sumOfUnique([1,1,1,1,1]) == 0,
                      S["1748"]().sumOfUnique([1,2,3,4,5]) == 15]),
]

def main():
    total = passed = 0
    for label, run in CASES:
        for i, ok in enumerate(run(), 1):
            total += 1
            if ok: passed += 1
            else: print("FAIL %s case %d" % (label, i))
    print("%d/%d PASS" % (passed, total))
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
