# 345. Reverse Vowels of a String
# Difficulty: Easy
# https://leetcode.com/problems/reverse-vowels-of-a-string/
# Time: O(n) | Space: O(n)


# My solution – two pointers, inner loops skip non-vowels
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        left, right = 0, len(s) - 1
        s = list(s)

        while left < right:
            while left < right and s[left] not in vowels:
                left += 1

            while left < right and s[right] not in vowels:
                right -= 1

            s[left], s[right] = s[right], s[left]

            left += 1
            right -= 1

        return ''.join(s)


# Alternative – two pointers, single loop with if/elif/else
class SolutionSingleLoop:
    def reverseVowels(self, s: str) -> str:
        chars = list(s)
        vowels = set('aeiouAEIOU')
        left, right = 0, len(chars) - 1

        while left < right:
            if chars[left] not in vowels:
                left += 1
            elif chars[right] not in vowels:
                right -= 1
            else:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1

        return ''.join(chars)
