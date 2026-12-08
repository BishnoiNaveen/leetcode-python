# 1. Two Sum (Easy)
# https://leetcode.com/problems/two-sum/
# Submission: https://leetcode.com/problems/two-sum/submissions/2210747965/
# Runtime: 2 ms | Memory: 20.23 MB

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i
        return []
