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

        # bfs + hashmap
        # 1.use a map to store orig node with copied node
        # 2. use a queue to store orig nodes that need to explore
        # 3.pop a node from the queue and explore its neighbor
        #   - if neighbor is not in the map, create a copy
        #   - add the orig node to the queue
        #   - connect the copied node
        # 4.return the copy of the starting node
        
        if not node:
            return None

        mapping = {}
        mapping[node] = Node(node.val)
        queue = deque([node])

        while queue:
            curr = queue.popleft()
            for nei in curr.neighbors:
                if nei not in mapping:
                    mapping[nei] = Node(nei.val)
                    queue.append(nei)
            
                mapping[curr].neighbors.append(mapping[nei])
        
        return mapping[node]
