# 46. Permutations
# Difficulty: Medium
# https://leetcode.com/problems/permutations/
# Time: O(n² * n!) | Space: O(n)
from typing import List


# My solution – backtracking with "in comb" check (solved with AI hints)
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result, comb = [], []

        def backtrack():
            if len(comb) == n:
                result.append(comb[:])
                return

            for i in range(n):
                if nums[i] in comb:
                    continue
                comb.append(nums[i])
                backtrack()
                comb.pop()

        backtrack()
        return result


# Optimized version – in-place swapping, no membership checks
# Time: O(n * n!) | Space: O(n)
class SolutionSwap:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def backtrack(start):
            if start == len(nums):
                result.append(nums[:])
                return
            for i in range(start, len(nums)):
                nums[start], nums[i] = nums[i], nums[start]
                backtrack(start + 1)
                nums[start], nums[i] = nums[i], nums[start]

        backtrack(0)
        return result
