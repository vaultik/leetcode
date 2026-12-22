# 49. Group Anagrams
# Difficulty: Medium
# https://leetcode.com/problems/group-anagrams/
# Time: O(n * k log k) | Space: O(n * k)
from typing import List
from collections import defaultdict


# My solution – sorted word as key, result list + index map
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]

        result = [[strs[0]]]
        sign = {tuple(sorted(strs[0])): 0}

        for s in strs[1:]:
            sort_word = tuple(sorted(s))
            if sort_word in sign:
                result[sign[sort_word]].append(s)
            else:
                sign[sort_word] = len(result)
                result.append([s])

        return result


# Alternative – sorted word as key, dict of lists
class SolutionDict:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sign = {}

        for s in strs:
            sort_word = tuple(sorted(s))
            if sort_word in sign:
                sign[sort_word].append(s)
            else:
                sign[sort_word] = [s]

        return list(sign.values())


# Optimized version – letter counts as key, no sorting
# Time: O(n * k) | Space: O(n * k)
class SolutionCount:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            counts = [0] * 26
            for ch in s:
                counts[ord(ch) - ord('a')] += 1
            groups[tuple(counts)].append(s)

        return list(groups.values())
