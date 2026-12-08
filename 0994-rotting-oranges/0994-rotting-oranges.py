class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        if not grid:
            return 0
        
        from collections import deque
        queue = deque([])
        visited = set()
        fresh = 0
        minute = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    fresh += 1
                elif grid[row][col] == 2:
                    queue.append([row, col])
                    visited.add((row, col))
        
        if fresh == 0:
            return 0
            
        fresh, minute = self.bfs(grid, queue, fresh, visited, minute)

        return minute if fresh == 0 else -1

    
    def bfs(self, grid, queue, fresh, visited, minute):

        DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]
        
        while queue and fresh > 0:
            sz = len(queue)
            
            for i in range(sz):
                x, y = queue.popleft()
            
                for dir_x, dir_y in DIRECTIONS:
                    new_x = dir_x + x
                    new_y = dir_y + y

                    if 0 <= new_x < len(grid) and 0 <= new_y < len(grid[0]) and (new_x, new_y) not in visited and grid[new_x][new_y] == 1:
                        queue.append([new_x,new_y])
                        visited.add((new_x, new_y))
                        fresh -= 1
            minute += 1

        return fresh, minute