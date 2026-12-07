class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        self.parent[root_y] = root_x
        return True

class Solution:
    def numIslands2(self, m: int, n: int, positions: list[list[int]]) -> list[int]:
        res = []
        grid = [[0] * n for _ in range(m)]
        un = UnionFind(m * n)
        island = 0 

        DIRECTIONS = [(1,0), (0,1), (-1,0), (0,-1)]

        for x, y in positions:
            #如果重複給定一樣的位子 第二次讀取時他就已經是陸地 (除非面試官保證每次給的座標都不會重複，那這三行就完全不需要寫)
            if grid[x][y] == 1:
                res.append(island)
                continue

            #第一次讀取這個位子 他要從水改成陸地
            grid[x][y] = 1
            island += 1
            for dir_x, dir_y in DIRECTIONS:
                new_x = x + dir_x
                new_y = y + dir_y
                if 0 <= new_x < m and 0 <= new_y < n and grid[new_x][new_y] == 1:
                    node = x * n + y
                    new_node = new_x * n + new_y

                    if un.union(node, new_node):
                        island -= 1

            res.append(island)

        return res