# 338. Counting Bits
# Difficulty: Easy
# https://leetcode.com/problems/counting-bits/
# Time: O(n) | Space: O(n)
from typing import List


# My solution – DP: bits(i) = bits(i // 2) + last bit (solved with AI hints)
class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)

        for i in range(1, n + 1):
            ans[i] = ans[i // 2] + i % 2

        return ans


# Optimized version – same DP with bit operations
class SolutionBit:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)

        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)

        return ans


# Alternative – clear the lowest set bit (Brian Kernighan)
class SolutionKernighan:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)

        for i in range(1, n + 1):
            ans[i] = ans[i & (i - 1)] + 1

        return ans
