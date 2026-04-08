# You are given two strings s and p where p is a subsequence of s. 
# You are also given a distinct 0-indexed integer array removable containing a subset of indices of s (s is also 0-indexed).
#
# You want to choose an integer k (0 <= k <= removable.length) such that, 
# after removing k characters from s using the first k indices in removable, p is still a subsequence of s. 
# More formally, you will mark the character at s[removable[i]] for each 0 <= i < k, 
# then remove all marked characters and check if p is still a subsequence.
#

# Return the maximum k you can choose such that p is still a subsequence of s after the removals.
#
# A subsequence of a string is a new string generated from the original string with some characters 
# (can be none) deleted without changing the relative order of the remaining characters.



# Solution: we need to create a function to check for a given k whether the string is still a substring. as for determining k
# we can use binary search on removable to more efficiently find the maximum k where isSub is still true
class Solution(object):
    def maximumRemovals(self, s, p, removable):
        """
        :type s: str
        :type p: str
        :type removable: List[int]
        :rtype: int
        """

        def isSub(k):
            removed = set(removable[:k])
            j = 0

            for i in range(len(s)):
                if i in removed:
                    continue
                if j < len(p) and s[i] == p[j]:
                    j += 1
                if j == len(p):
                    return True

            return j == len(p)

        left = 0
        right = len(removable)
        res = 0

        while left <= right:
            mid = (left + right) // 2

            if isSub(mid):
                res = mid
                left = mid + 1
            else:
                right = mid - 1

        return res