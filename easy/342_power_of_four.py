# 342. Power of Four
# Difficulty: Easy
# https://leetcode.com/problems/power-of-four/
# Time: O(log n) | Space: O(1)


# My solution – divide by 4 while divisible
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n <= 0:
            return False

        while n % 4 == 0:
            n //= 4

        return n == 1


# Optimized version – 4^15 = 2^30 is the largest power of 4 in 32-bit int,
# n % 3 == 1 filters out powers of two that are not powers of four
# Time: O(1) | Space: O(1)
class SolutionMath:
    def isPowerOfFour(self, n: int) -> bool:
        return n > 0 and 4**15 % n == 0 and n % 3 == 1
