# 50. Pow(x, n)
# Difficulty: Medium
# https://leetcode.com/problems/powx-n/
# Time: O(log n) | Space: O(1)


# My solution – built-in power operator
class Solution:
    def myPow(self, x: float, n: int) -> float:
        return x ** n


# Optimized version – fast exponentiation (binary exponentiation), recursive
# Time: O(log n) | Space: O(log n)
class SolutionFast:
    def myPow(self, x: float, n: int) -> float:
        def power(k: int) -> float:
            if k == 0:
                return 1
            half = power(k // 2)
            if k % 2 == 0:
                return half * half
            else:
                return x * half * half

        result = power(abs(n))
        return 1 / result if n < 0 else result
