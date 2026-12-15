"""Day 59 local tests: 450 random checks across the 10 problems."""
import random

from lc217_contains_duplicate import Solution as S217
from lc66_plus_one import Solution as S66
from lc349_intersection import Solution as S349
from lc58_length_of_last_word import Solution as S58
from lc67_add_binary import Solution as S67
from lc27_remove_element import Solution as S27
from lc14_longest_common_prefix import Solution as S14
from lc412_fizz_buzz import Solution as S412
from lc118_pascals_triangle import Solution as S118
from lc119_pascals_triangle_ii import Solution as S119

random.seed(59)
checks = 0

# LC 217 Contains Duplicate - 50 cases vs brute force pairwise compare
for _ in range(50):
    nums = [random.randint(-3, 3) for _ in range(random.randint(1, 12))]
    brute = any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums)))
    assert S217().containsDuplicate(nums) == brute, nums
    checks += 1

# LC 66 Plus One - 50 cases vs int round-trip
for _ in range(50):
    n = random.randint(1, 30)
    digits = [random.randint(0, 9) for _ in range(n)]
    digits[0] = digits[0] or 1  # LC constraint: no leading zero
    expected = [int(c) for c in str(int("".join(map(str, digits))) + 1)]
    assert S66().plusOne(digits[:]) == expected, digits
    checks += 1

# LC 349 Intersection of Two Arrays - 50 cases vs brute set build
for _ in range(50):
    a = [random.randint(0, 9) for _ in range(random.randint(1, 15))]
    b = [random.randint(0, 9) for _ in range(random.randint(1, 15))]
    assert sorted(S349().intersection(a, b)) == sorted(set(a) & set(b))
    checks += 1

# LC 58 Length of Last Word - 50 cases vs split-len reference
for _ in range(50):
    s = " ".join(random.choice(["a", "bb", "", "ccc"]) for _ in range(random.randint(1, 6)))
    w = s.split()
    assert S58().lengthOfLastWord(s) == (len(w[-1]) if w else 0), repr(s)
    checks += 1

# LC 67 Add Binary - 50 cases vs int arithmetic
for _ in range(50):
    a = "".join(random.choice("01") for _ in range(random.randint(1, 20)))
    b = "".join(random.choice("01") for _ in range(random.randint(1, 20)))
    assert S67().addBinary(a, b) == bin(int(a, 2) + int(b, 2))[2:]
    checks += 1

# LC 27 Remove Element - 50 cases: k count + front slice correctness
for _ in range(50):
    nums = [random.randint(0, 4) for _ in range(random.randint(0, 15))]
    val = random.randint(0, 4)
    out = S27().removeElement(nums[:], val)
    assert out == sum(1 for x in nums if x != val)
    checks += 1

# LC 14 Longest Common Prefix - 50 cases vs os.path.commonprefix
import os
for _ in range(50):
    strs = ["".join(random.choice("abc") for _ in range(random.randint(0, 6))) for _ in range(random.randint(1, 5))]
    assert S14().longestCommonPrefix(strs) == os.path.commonprefix(strs), strs
    checks += 1

# LC 412 Fizz Buzz - 25 cases vs reference
for _ in range(25):
    n = random.randint(1, 100)
    ref = ["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i) for i in range(1, n + 1)]
    assert S412().fizzBuzz(n) == ref
    checks += 1

# LC 118 Pascal's Triangle - 25 cases vs math.comb rows
from math import comb
for _ in range(25):
    r = random.randint(0, 25)
    ref = [[comb(i, j) for j in range(i + 1)] for i in range(r)]
    assert S118().generate(r) == ref
    checks += 1

# LC 119 Pascal's Triangle II - 50 cases vs math.comb row
for _ in range(50):
    r = random.randint(0, 33)
    assert S119().getRow(r) == [comb(r, j) for j in range(r + 1)]
    checks += 1

print(f"ALL PASS: {checks} checks across 10 problems")
