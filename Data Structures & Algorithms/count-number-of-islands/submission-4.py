class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # go through the grid, if u reach a "1", bfs/dfs and mark every neighbouring
        # "1" as 0 when u push into the frontier 
        # increment count of islands 

        num_islands = 0
        
        def bfs(grid, x, y):
            queue = deque([(x, y)])
            grid[x][y] = "0"
            directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
            while queue:
                c_x, c_y = queue.popleft()
                for d in directions:
                    n_x, n_y = c_x + d[0], c_y + d[1]
                    if 0 <= n_x < len(grid) and 0 <= n_y < len(grid[0]):
                        if grid[n_x][n_y] == "1":
                            queue.append((n_x, n_y))
                            grid[n_x][n_y] = "0"

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == "1":
                    bfs(grid, x, y)
                    num_islands += 1
        
        return num_islands
