# LC 1502 Can Make Arithmetic Progression From Sequence - sort then check
class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr.sort()
        d = arr[1] - arr[0]
        return all(arr[i + 1] - arr[i] == d for i in range(len(arr) - 1))
