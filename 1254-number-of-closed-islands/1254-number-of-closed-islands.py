class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        from collections import deque
        queue = deque([])

        visited = set()
        island = 0

        # Step 1: Mark all boundary-connected islands: 把邊界的0跟他相連的0都先排除掉
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if row == 0 or row == (len(grid)-1) or col == 0 or col == (len(grid[0]) - 1):
                    if grid[row][col] == 0:
                        queue.append([row, col])
                        visited.add((row, col))
                        self.bfs(grid, queue, visited)

        # Step 2: Count remaining closed islands: 剩下就跟一般 數島 相同
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0 and (row, col) not in visited:
                    queue.append([row, col])
                    visited.add((row, col))
                    self.bfs(grid, queue, visited)
                    island += 1

        return island

    def bfs(self, grid, queue, visited):

        DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]

        while queue:
            x, y = queue.popleft()
            for dir_x, dir_y in DIRECTIONS:
                new_x = dir_x + x
                new_y = dir_y + y

                if 0 <= new_x < len(grid) and 0 <= new_y < len(grid[0]) and (new_x, new_y) not in visited and grid[new_x][new_y] == 0:
                    queue.append([new_x, new_y])
                    visited.add((new_x, new_y))                    