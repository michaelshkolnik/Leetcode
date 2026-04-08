#You are given an integer array nums and an integer k.
#In one operation, you can pick two numbers from the array whose sum equals k and remove them from the array.
#Return the maximum number of operations you can perform on the array.


# Solution: we can create a map, populate it, and perform the operation if the appropriate element is found in the map
# by decrementing its count
class Solution(object):
    def maxOperations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        m = {}
        res = 0
        for n in nums:
            if k - n in m and m[k - n] > 0:
                m[k-n] -= 1
                res += 1
            elif n not in m:
                m[n] = 1
            else:
                m[n] += 1

        return res