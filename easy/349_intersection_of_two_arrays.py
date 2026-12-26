# 349. Intersection of Two Arrays
# Difficulty: Easy
# https://leetcode.com/problems/intersection-of-two-arrays/
# Time: O(n + m) | Space: O(n + m)
from typing import List


# My solution – two sets, list comprehension
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        set1, set2 = set(nums1), set(nums2)
        return [num for num in set1 if num in set2]


# Optimized version – set intersection operator
class SolutionClean:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return list(set(nums1) & set(nums2))
