# Given a 2D grid consists of 0s (land) and 1s (water). 
# An island is a maximal 4-directionally connected group of 0s 
# and a closed island is an island totally (all left, top, right, bottom) surrounded by 1s.
#
# Return the number of closed islands.
#

class Solution(object):
    def closedIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        ROWS = len(grid)
        COLS = len(grid[0])
            

        def dfs(r, c):
            if r >= ROWS or c >= COLS or c < 0 or r < 0:
                return 0
            if grid[r][c] == 1 or (r, c) in visit:
                return 1
            
            visit.add((r, c))
            return min(
                dfs(r, c + 1), dfs(r, c - 1), dfs(r + 1, c), dfs(r - 1, c)
            )


            

        res = 0
        visit = set()

        for r in range(ROWS):
            for c in range(COLS):
                if not grid[r][c] and (r, c) not in visit:
                    res += dfs(r, c)

        
        return res
        


       


        
        