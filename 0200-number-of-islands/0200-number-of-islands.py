class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        visited = set()
        island = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and (row, col) not in visited:
                    visited.add((row, col))
                    self.dfs(grid, row, col, visited)
                    island += 1

        return island

    def dfs(self, grid, x, y, visited):
        DIRECTIONS = [(1,0), (0,1), (0,-1), (-1,0)]

        for dir_x, dir_y in DIRECTIONS:
            new_x = x + dir_x
            new_y = y + dir_y
            if 0 <= new_x < len(grid) and 0 <= new_y < len(grid[0]) and (new_x, new_y) not in visited and grid[new_x][new_y] == "1":
                visited.add((new_x, new_y))
                self.dfs(grid, new_x, new_y, visited)