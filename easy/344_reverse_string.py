# 344. Reverse String
# Difficulty: Easy
# https://leetcode.com/problems/reverse-string/
# Time: O(n) | Space: O(1)
from typing import List


# My solution – two pointers
class Solution:
    def reverseString(self, s: List[str]) -> None:
        left, right = 0, len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


# My solution – built-in reverse
class SolutionBuiltin:
    def reverseString(self, s: List[str]) -> None:
        s.reverse()


# Alternative – swap only half of the list using negative indices
class SolutionHalf:
    def reverseString(self, s: List[str]) -> None:
        for i in range(len(s) // 2):
            s[i], s[-i - 1] = s[-i - 1], s[i]
