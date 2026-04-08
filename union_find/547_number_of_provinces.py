# There are n cities. Some of them are connected, while some are not. If city a is connected directly with city b, 
# and city b is connected directly with city c, then city a is connected indirectly with city c.
#
# A province is a group of directly or indirectly connected cities and no other cities outside of the group.
# 
# You are given an n x n matrix isConnected where isConnected[i][j] = 1 if the ith city 
# and the jth city are directly connected, and isConnected[i][j] = 0 otherwise.
# Return the total number of provinces.



# Solution: We can implement union-find, as our goal is to find the number of
# connected components (provinces are components made up of towns)
class Solution(object):
    def findCircleNum(self, isConnected):
        n = len(isConnected)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX != rootY:
                parent[rootY] = rootX

        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j] == 1:
                    union(i, j)

        provinces = 0
        for i in range(n):
            if find(i) == i:
                provinces += 1

        return provinces