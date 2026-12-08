# 13. Roman to Integer (Easy)
# https://leetcode.com/problems/roman-to-integer/
# Submission: https://leetcode.com/problems/roman-to-integer/submissions/2211352941/
# Runtime: 11 ms | Memory: 19.22 MB

class Solution:
    def romanToInt(self, s: str) -> int:
        val = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        prev = 0
        for ch in reversed(s):
            curr = val[ch]
            total += -curr if curr < prev else curr
            prev = curr
        return total
