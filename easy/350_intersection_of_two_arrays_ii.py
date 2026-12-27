# 350. Intersection of Two Arrays II
# Difficulty: Easy
# https://leetcode.com/problems/intersection-of-two-arrays-ii/
# Time: O(n * m) | Space: O(min(n, m))
from typing import List
from collections import Counter


# My solution – iterate the shorter list, pop matches from the longer one
class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        result = []
        if len(nums1) < len(nums2):
            min_nums, max_nums = nums1, nums2
        else:
            min_nums, max_nums = nums2, nums1

        for num in min_nums:
            if num in max_nums:
                temp = max_nums.pop(max_nums.index(num))
                result.append(temp)

        return result


# Alternative – same idea as a one-liner (mutates the longer input list)
class SolutionOneLiner:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) < len(nums2):
            min_nums, max_nums = nums1, nums2
        else:
            min_nums, max_nums = nums2, nums1

        return [max_nums.pop(max_nums.index(num)) for num in min_nums if num in max_nums]


# Optimized version – Counter of the shorter list, one pass over the longer one
# Time: O(n + m) | Space: O(min(n, m))
class SolutionCounter:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        counts = Counter(nums1)
        result = []

        for num in nums2:
            if counts[num] > 0:
                counts[num] -= 1
                result.append(num)

        return result
