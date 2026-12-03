# 48. Rotate Image
# Difficulty: Medium
# https://leetcode.com/problems/rotate-image/
# Time: O(n²) | Space: O(n²)
from typing import List


# My solution – build a rotated copy, then overwrite
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        temp = [[0] * n for _ in range(n)]

        for i in range(n):
            for j in range(n):
                temp[i][j] = matrix[n - 1 - j][i]

        matrix[:] = temp


# Optimized version – transpose + reverse each row, in-place
# Time: O(n²) | Space: O(1)
class SolutionInPlace:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        for row in matrix:
            row.reverse()


# Pythonic version – zip trick (extra memory)
class SolutionZip:
    def rotate(self, matrix: List[List[int]]) -> None:
        matrix[:] = zip(*matrix[::-1])
