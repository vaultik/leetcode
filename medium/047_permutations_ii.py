# 47. Permutations II
# Difficulty: Medium
# https://leetcode.com/problems/permutations-ii/
# Time: O(n * n!) | Space: O(n)
from typing import List
from collections import Counter


# My solution – sort + used flags to skip duplicates (solved with AI hints)
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result, comb = [], []
        used = [False] * n
        nums_sort = sorted(nums)

        def backtrack():
            if len(comb) == n:
                result.append(comb[:])
                return

            for i in range(n):
                if used[i] or (i > 0 and nums_sort[i] == nums_sort[i - 1] and not used[i - 1]):
                    continue
                used[i] = True
                comb.append(nums_sort[i])
                backtrack()
                comb.pop()
                used[i] = False

        backtrack()
        return result


# Alternative – Counter of remaining values, duplicates handled by design
class SolutionCounter:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        counts = Counter(nums)
        n = len(nums)
        result, comb = [], []

        def backtrack():
            if len(comb) == n:
                result.append(comb[:])
                return
            for x in counts:
                if counts[x] == 0:
                    continue
                counts[x] -= 1
                comb.append(x)
                backtrack()
                comb.pop()
                counts[x] += 1

        backtrack()
        return result
