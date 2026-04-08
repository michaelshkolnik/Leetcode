# Given the root of a binary tree, the level of its root is 1, the level of its children is 2, and so on.
# Return the smallest level x such that the sum of all the values of nodes at level x is maximal.
#

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxLevelSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
class Solution(object):
    def maxLevelSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        q = deque()
        if root:
            q.append(root)

        maxsum = float('-inf')
        level = 1
        res = 1

        while q:
            currsum = 0
            levelsize = len(q)

            for _ in range(levelsize):
                node = q.popleft()
                currsum += node.val

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if currsum > maxsum:
                maxsum = currsum
                res = level

            level += 1

        return res
    


