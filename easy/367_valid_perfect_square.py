# 367. Valid Perfect Square
# Difficulty: Easy
# https://leetcode.com/problems/valid-perfect-square/
# Time: O(log n) | Space: O(1)


# My solution – binary search on the root
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left, right = 1, num

        while left <= right:
            mid = (left + right) // 2
            mid_x2 = mid * mid

            if mid_x2 == num:
                return True
            elif mid_x2 > num:
                right = mid - 1
            else:
                left = mid + 1

        return False


# Optimized version – Newton's method, converges much faster than binary search
class SolutionNewton:
    def isPerfectSquare(self, num: int) -> bool:
        x = num

        while x * x > num:
            x = (x + num // x) // 2

        return x * x == num
