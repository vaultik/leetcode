# 326. Power of Three
# Difficulty: Easy
# https://leetcode.com/problems/power-of-three/
# Time: O(log n) | Space: O(1)


# My solution – divide by 3 while divisible
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n <= 0:
            return False

        while n % 3 == 0:
            n //= 3

        return n == 1


# Optimized version – 3^19 is the largest power of 3 in 32-bit int, O(1)
# Time: O(1) | Space: O(1)
class SolutionMath:
    def isPowerOfThree(self, n: int) -> bool:
        return n > 0 and 3**19 % n == 0
