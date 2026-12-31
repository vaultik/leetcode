# 54. Spiral Matrix
# Difficulty: Medium
# https://leetcode.com/problems/spiral-matrix/
# Time: O(m * n * min(m, n)) | Space: O(m * n)
from typing import List


# My solution – peel off the top row, right column, bottom row, left column
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        temp_matrix = [x[:] for x in matrix]

        def is_temp_matrix_exists():
            nonlocal temp_matrix
            return False if not temp_matrix or not len(temp_matrix[0]) > 0 else True

        def hor(is_bottom: bool):
            if not is_temp_matrix_exists():
                return
            nonlocal temp_matrix

            if is_bottom:
                result.extend(reversed(temp_matrix[-1]))
                temp_matrix = temp_matrix[:-1]
            else:
                result.extend(temp_matrix[0])
                temp_matrix = temp_matrix[1:]

        def vert(is_right: bool):
            if not is_temp_matrix_exists():
                return
            nonlocal temp_matrix

            if is_right:
                for num in range(len(temp_matrix)):
                    result.append(temp_matrix[num].pop())
            else:
                temp_left_result = []
                for num in range(len(temp_matrix)):
                    temp_left_result.append(temp_matrix[num].pop(0))
                result.extend(reversed(temp_left_result))

        while is_temp_matrix_exists():
            hor(False)
            vert(True)
            hor(True)
            vert(False)

        return result


# Optimized version – four shrinking boundaries, no copying
# Time: O(m * n) | Space: O(1) extra
class SolutionBoundaries:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            for j in range(left, right + 1):
                result.append(matrix[top][j])
            top += 1

            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])
                bottom -= 1

            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result
