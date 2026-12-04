# 292. Nim Game
# Difficulty: Easy
# https://leetcode.com/problems/nim-game/
# Time: O(1) | Space: O(1)


# My solution – modulo check
class Solution:
    def canWinNim(self, n: int) -> bool:
        return True if n % 4 != 0 else False


# Optimized version – bitwise AND instead of modulo
class SolutionBit:
    def canWinNim(self, n: int) -> bool:
        return (n & 3) != 0
