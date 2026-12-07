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

                #connect the cloned current node to the cloned neighbor
                mapping[curr].neighbors.append(mapping[nei])
        
        return mapping[node]