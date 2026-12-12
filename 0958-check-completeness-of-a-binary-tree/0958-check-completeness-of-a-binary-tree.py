# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCompleteTree(self, root: TreeNode | None) -> bool:
        
        queue = deque([root])
        end = False

        while queue:
            node = queue.popleft()

            if not node:
                end = True #end 代表的是 BFS 已經遇到第一個空位置
            else:
                if end: #遇到 None 之後，如果又遇到任何非空 node，就代表中間有缺口
                    return False

                queue.append(node.left)
                queue.append(node.right)

        return True
            
