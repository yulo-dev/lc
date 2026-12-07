"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        mapping = {} #node:copied node
        mapping[node] = Node(node.val)

        from collections import deque
        queue = deque([node])

        while queue:
            curr = queue.popleft()

            for nei in curr.neighbors:
                if nei not in mapping:
                    mapping[nei] = Node(nei.val)
                    queue.append(nei)

                mapping[curr].neighbors.append(mapping[nei])
        
        return mapping[node]



        if not node:
            return None

        old_new = {}
        old_new[node] = Node(node.val)
        queue = deque([node])

        while queue:
            curr = queue.popleft()
            for nei in curr.neighbors:
                if nei not in old_new:
                    old_new[nei] = Node(nei.val)
                    queue.append(nei) #queue 裡放舊的 → 用來遍歷、讀取原本的結構

                old_new[curr].neighbors.append(old_new[nei]) #dict 裡存新的 → 用來建立 clone 的連接

        return old_new[node]
