class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        traverse matrix:
        1) find all the rotten fruit -> put in a queue
        2) bfs from each rotten fruit 
        """
        # find all the rotten fruit :-)
        rotten = deque([])
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        min_minutes = 0
        num_fruits = 0
        visited = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 or grid[r][c] == 2:
                    num_fruits += 1
                if grid[r][c] == 2:
                    rotten.append((r,c,0))
                    visited += 1
        
        # bfs
        while rotten:
            curr_r, curr_c, time = rotten.popleft()
            for d in directions:
                n_r, n_c = curr_r + d[0], curr_c + d[1]
                if 0 <= n_r < len(grid) and 0 <= n_c < len(grid[0]):
                    if grid[n_r][n_c] == 1:
                        # will rot
                        rotten.append((n_r, n_c, time + 1))
                        min_minutes = time + 1
                        grid[n_r][n_c] = 2
                        visited += 1
        
        if visited == num_fruits:
            return min_minutes
        else:
            return -1



