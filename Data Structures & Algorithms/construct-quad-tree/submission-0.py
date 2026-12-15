"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def dfs(n, r,c):
            allsame = True

            for i in range(n):
                for j in range(n):
                    # if any pair of values are not same, we set var to false
                    if grid[r][c] != grid[r+i][c+j]:
                        allsame = False
                        break

            # if allsame is still True-> we have a leaf node
            if allsame:
                # value of leaf node will be top position of grid
                return Node(grid[r][c], True, None, None, None, None)

            # if n!=1 and not all coordinates are same value
            # we recursively compute dfs for all 4 children
            n = n//2
            topleft = dfs(n,r,c)
            topright = dfs(n,r, c+n)
            bottomleft = dfs(n,r+n,c)
            bottomright = dfs(n,r+n, c+n)
            return Node(0, False, topleft, topright, bottomleft, bottomright)

        # start from origin 0,0
        return dfs(len(grid), 0, 0)

