# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        from collections import deque

        queue_p = deque()
        queue_p.append(p)

        queue_q = deque()
        queue_q.append(q)


        while queue_p or queue_q:
            node_p = queue_p.popleft()
            node_q = queue_q.popleft()

            if not node_p and not node_q:
                continue

            if (node_p and not node_q) or (not node_p and node_q) or (node_p and node_q and node_p.val != node_q.val):
                return False

            #沒有左右節點他本身就會append None
            queue_p.append(node_p.left)
            queue_p.append(node_p.right)

            queue_q.append(node_q.left)
            queue_q.append(node_q.right)

        return True

