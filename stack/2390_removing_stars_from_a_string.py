# You are given a string s, which contains stars *.
# In one operation, you can:
# Choose a star in s.
# Remove the closest non-star character to its left, as well as remove the star itself.
# Return the string after all stars have been removed.
# Note:
# The input will be generated such that the operation is always possible.
# It can be shown that the resulting string will always be unique.


# Solution: We can create a stack, and whenever we encounter a *, we simply pop the last character we added
# afterwards, we format and return
class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for c in s:
            if c != '*':
                stack.append(c)
            else:
                stack.pop()

        return "".join(stack)