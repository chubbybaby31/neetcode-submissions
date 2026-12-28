# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        return self.bfs(root)
    
    def bfs(self, root):
        q = collections.deque([root])
        output = []

        while len(q) > 0:
            layer_length = len(q)
            layer = []
            for i in range(layer_length):
                node = q.popleft()
                if node:
                    layer.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if len(layer) > 0: output.append(layer)
        
        return output