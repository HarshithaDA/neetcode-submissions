class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # dfs algorithm
        # viist every land of the graph and find permieter
        # go all 4 directions and check with of its neighbours are also land
        # set for visited - keep track of all positions (i,j) we have visited
        # if theres nothing in neighbour - its a boundry so we add that to total since we add that side to our perimeter
        
        visit = set()

        def dfs(i, j):
            # check if out of bounds, i & j positive, and if the position we are in is in is water
            if i >= len(grid) or j >= len(grid[0]) or \
            i < 0 or j < 0 or grid[i][j] == 0:
                return 1

            # already visited
            if (i,j) in visit:
                return 0

            # add current cell to visit
            visit.add((i,j))
            # grid cell, add to perimeter - check dfs on all neighbours
            perim = dfs(i, j+1)
            perim += dfs(i+1, j)
            perim += dfs(i, j-1)
            perim += dfs(i-1, j)

            return perim

        # iterate over grid to find the one cell that is land, and if we have a position that is non zero, call dfs
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]:
                    return dfs(i,j)
