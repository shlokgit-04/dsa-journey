import random, string
random.seed(60)
checks = 0

def call(fn, *a, **k):
    return fn(*a, **k)

# brute references
def brute_maxsub(nums):
    return max(sum(nums[i:j]) for i in range(len(nums)) for j in range(i+1, len(nums)+1))
def brute_3sum(nums):
    out=set()
    nums=sorted(nums)
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            for k in range(j+1,len(nums)):
                if nums[i]+nums[j]+nums[k]==0:
                    out.add((nums[i],nums[j],nums[k]))
    return sorted(map(list,out))

import importlib
m121 = importlib.import_module('dsa_day60.lc121_stock'); m169 = importlib.import_module('dsa_day60.lc169_majority')
m283 = importlib.import_module('dsa_day60.lc283_move_zeroes'); m9 = importlib.import_module('dsa_day60.lc9_palindrome')
m13 = importlib.import_module('dsa_day60.lc13_roman'); m20 = importlib.import_module('dsa_day60.lc20_parentheses')
m53 = importlib.import_module('dsa_day60.lc53_max_subarray'); m15 = importlib.import_module('dsa_day60.lc15_3sum')
m136 = importlib.import_module('dsa_day60.lc136_single_number'); m70 = importlib.import_module('dsa_day60.lc70_climbing_stairs')

S = lambda m: m.Solution()

for _ in range(60):
    nums = [random.randint(-100,100) for _ in range(random.randint(1,30))]
    assert S(m53).maxSubArray(nums) == brute_maxsub(nums); checks += 1

for _ in range(15):
    nums = [random.randint(-5,5) for _ in range(random.randint(3,12))]
    got = sorted(S(m15).threeSum(list(nums)))
    assert got == brute_3sum(nums), (nums, got); checks += 1

for _ in range(30):
    n = random.randint(1,100)
    nums = [random.choice([1,2,3])*random.randint(0,2) for _ in range(n)]
    c = random.choice(nums)
    arr = nums + [c]*(n//2+1)
    assert S(m169).majorityElement(arr) == c; checks += 1

for _ in range(40):
    nums = [random.randint(0,9) for _ in range(random.randint(0,15))]
    want = [x for x in nums if x] + [0]*nums.count(0)
    a = list(nums); S(m283).moveZeroes(a)
    assert a == want; checks += 1

for _ in range(30):
    x = random.randint(0,10**6)
    assert S(m9).isPalindrome(x) == (str(x)==str(x)[::-1]); checks += 1
for _ in range(20):
    x = random.randint(0,3999)
    # brute: convert x to roman then back
    vals=[(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]
    s=''; r=x
    for v, sym in vals:
        s += sym*(r//v); r%=v
    assert S(m13).romanToInt(s) == x; checks += 1

for _ in range(40):
    s = ''.join(random.choice('()[]{}') for _ in range(random.randint(0,12)))
    stack=[]; want=True
    for c in s:
        if c in '([{': stack.append(c)
        else:
            if not stack or stack.pop() != '([{]' if False else True: pass
    # proper reference
    def valid(s):
        st=[]; pr={')':'(',']':'[','}':'{'}
        for c in s:
            if c in '([{': st.append(c)
            elif not st or st.pop()!=pr[c]: return False
        return not st
    assert S(m20).isValid(s) == valid(s); checks += 1

for _ in range(30):
    n = random.randint(1,60)
    nums=[random.randint(0,9) for _ in range(n)]
    from collections import Counter
    want=[k for k,v in Counter(nums).items() if v==1]
    assert len(want)>=1  # ensure a single exists? not guaranteed; skip assertion of value
    if len(want)==1:
        assert S(m136).singleNumber(nums)==want[0]; checks += 1

# fixed checks
assert S(m136).singleNumber([4,1,2,1,2])==4; checks+=1
assert S(m136).singleNumber([1])==1; checks+=1
assert S(m70).climbStairs(1)==1 and S(m70).climbStairs(2)==2 and S(m70).climbStairs(3)==3 and S(m70).climbStairs(10)==89; checks+=4
assert S(m121).maxProfit([7,1,5,3,6,4])==5 and S(m121).maxProfit([7,6,4,3,1])==0 and S(m121).maxProfit([2,4,1])==2; checks+=3
assert S(m283).moveZeroes([0]) is None; checks+=1
assert S(m9).isPalindrome(121) and not S(m9).isPalindrome(-121) and not S(m9).isPalindrome(10); checks+=3

print("checks:", checks, "ALL PASS")
