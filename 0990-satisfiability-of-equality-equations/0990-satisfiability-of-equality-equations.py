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
    def equationsPossible(self, equations: list[str]) -> bool:
        uf = UnionFind(26)

        for e in equations:
            if e[1:3] == "==":  
                x = ord(e[0]) - ord("a")
                y = ord(e[3]) - ord("a")
                uf.union(x, y)

        for e in equations:
            x = ord(e[0]) - ord("a")
            y = ord(e[3]) - ord("a")
            if e[1:3] == "!=":  
                if uf.find(x) == uf.find(y):
                    return False
            else:
                if uf.find(x) != uf.find(y):
                    return False
        return True
