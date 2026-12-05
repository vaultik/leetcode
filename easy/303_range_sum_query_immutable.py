# 303. Range Sum Query - Immutable
# Difficulty: Easy
# https://leetcode.com/problems/range-sum-query-immutable/
# Time: O(n) per query | Space: O(1)
from typing import List
from itertools import accumulate


# My solution – slice and sum on every query
class NumArray:
    def __init__(self, nums: List[int]):
        self.nums = nums

    def sumRange(self, left: int, right: int) -> int:
        return sum(self.nums[left:right + 1])


# Optimized version – prefix sums via accumulate
# Time: O(n) init, O(1) per query | Space: O(n)
class NumArrayPrefix:
    def __init__(self, nums: List[int]):
        self.prefix = [0, *accumulate(nums)]

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]


# Alternative – prefix sums built manually
class NumArrayPrefixManual:
    def __init__(self, nums: List[int]):
        self.prefix = [0] * (len(nums) + 1)

        for i, x in enumerate(nums):
            self.prefix[i + 1] = self.prefix[i] + x

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]
