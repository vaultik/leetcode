# 43. Multiply Strings
# Difficulty: Medium
# https://leetcode.com/problems/multiply-strings/
# Time: O(m*n) | Space: O(m+n)


# My solution – grade school multiplication (solved with AI hints)
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == '0' or num2 == '0':
            return '0'

        m, n = len(num1), len(num2)
        result = [0] * (m + n)

        for i in range(m):
            for j in range(n):
                result[i + j + 1] += (ord(num1[i]) - ord('0')) * (ord(num2[j]) - ord('0'))

        res = []
        remain = 0

        for k in result[::-1]:
            k += remain
            digit = k % 10
            remain = k // 10
            res.append(digit)

        result = ''
        for digit in res[::-1]:
            result += chr(digit + ord('0'))

        idx_last_null = 0
        while idx_last_null < len(result) and result[idx_last_null] == '0':
            idx_last_null += 1

        return result[idx_last_null:]


# Optimized version – cleaner carry propagation
class SolutionClean:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == '0' or num2 == '0':
            return '0'

        m, n = len(num1), len(num2)
        digits = [0] * (m + n)

        for i in range(m - 1, -1, -1):
            d1 = ord(num1[i]) - 48
            for j in range(n - 1, -1, -1):
                total = digits[i + j + 1] + d1 * (ord(num2[j]) - 48)
                digits[i + j + 1] = total % 10
                digits[i + j] += total // 10

        start = 1 if digits[0] == 0 else 0
        return ''.join(chr(d + 48) for d in digits[start:])
