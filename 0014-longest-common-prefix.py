# 14. Longest Common Prefix (Easy)
# https://leetcode.com/problems/longest-common-prefix/
# Submission: https://leetcode.com/problems/longest-common-prefix/submissions/2212220685/
# Runtime: 0 ms (Beats 100.00%) | Memory: 19.25 MB

from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        prefix = strs[0]
        for s in strs[1:]:
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix
