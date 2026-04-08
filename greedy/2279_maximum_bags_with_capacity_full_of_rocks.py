# You have n bags numbered from 0 to n - 1. You are given two 0-indexed integer arrays capacity and rocks
# The ith bag can hold a maximum of capacity[i] rocks and currently contains rocks[i] rocks.
# You are also given an integer additionalRocks, the number of additional rocks you can place in any of the bags.
# 
# Return the maximum number of bags that could have full capacity after placing the additional rocks in some bags.



class Solution(object):
    def maximumBags(self, capacity, rocks, additionalRocks):
        """
        :type capacity: List[int]
        :type rocks: List[int]
        :type additionalRocks: int
        :rtype: int
        """
        # we can subtract rocks from capacity to get the amt of rocks needed to fill the i-th bag
        # we can then sort this, and go from lowest->highest amt of rocks needed until we run out of additional rocks
        # to maximize the # filled

        # 1 1 0 1, sort 0 1 1 1, add 1 for 0, add 1 sub 1, add 1 sub 1 gives us 3 bags
        # 8, 0, 2, sort 0, 2, 8, add 1 for 0, add 1 sub 2, add 1 sub 8, gives us 3 bags

        needed = [0] * len(capacity)
        for i in range(0, len(capacity)):
            needed[i] = capacity[i] - rocks[i]

        needed.sort()

        res = 0
        for n in needed:
            
            if n <= additionalRocks:
                additionalRocks = additionalRocks - n 
                res = res + 1
            
        return res