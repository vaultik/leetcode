# 45. Jump Game II
# Difficulty: Medium
# https://leetcode.com/problems/jump-game-ii/
# Time: O(n) | Space: O(1)
from typing import List


# My solution – work backwards from target
class Solution:
    def jump(self, nums: List[int]) -> int:
        target = len(nums) - 1
        left, count_steps = 0, 0

        while target > 0:
            while left < target:
                if nums[left] >= target - left:
                    target = left
                    count_steps += 1
                    break
                left += 1
            left = 0

        return count_steps


# Optimized version – greedy sliding window, O(n)
class SolutionGreedy:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        window_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == window_end:
                jumps += 1
                window_end = farthest

        return jumps
