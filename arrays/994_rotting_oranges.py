# You are given an m x n grid where each cell can have one of three values:
# 0 representing an empty cell,
# 1 representing a fresh orange, or
# 2 representing a rotten orange.
# Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.
# Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return -1.
# 
#    

# Solution: The idea is to use a multi-source breadth-first search. We need to have multiple sources to account
# for the fact that each rotten orange spreads its rot at each unit of time. We keep track of fresh oranges at the start, 
# because if there are any left at the end of our loop, they are unreachable, so we return -1. Otherwise, all have rotted
# so we return time, which keep tracks of how much time has elapsed
class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        ROW, COL = len(grid), len(grid[0])

        time, fresh = 0, 0

        q = deque()

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append([r, c])

        directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]

        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc
                    if (row < 0 or row == len(grid) or col < 0 or col == len(grid[0]) or grid[row][col] != 1):
                        continue
                    grid[row][col] = 2
                    q.append([row, col])
                    fresh -= 1
            
            time += 1
        
        return time if fresh == 0 else -1