
# You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

# Find two lines that together with the x-axis form a container, such that the container contains the most water.

# Return the maximum amount of water a container can store.

# Notice that you may not slant the container.


# Solution: The amount of water in a container is limited by whichever wall is shortest, so our solution will
# find the best possible wall on each side, in terms of water stored


class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        left = 0
        right = len(height) - 1
        res = 0

        while left <= right:
            if height[left] < height[right]:
                curr = height[left] * (right - left)
                left += 1
            else:
                curr = height[right] * (right - left)
                right -= 1
            
            if curr > res:
                res = curr

        
        return res