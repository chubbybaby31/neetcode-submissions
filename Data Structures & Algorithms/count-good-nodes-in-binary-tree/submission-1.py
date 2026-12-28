# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        output = []
        def dfs(node, maximum):
            if not node: return

            if node.val >= maximum: output.append(node.val)

            dfs(node.right, max(node.val, maximum))
            dfs(node.left, max(node.val, maximum))
        
        dfs(root, -101)
        return len(output)