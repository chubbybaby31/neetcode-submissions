# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maximum, count):
            if not node: return count

            if node.val >= maximum: count += 1

            count = dfs(node.right, max(node.val, maximum), count)
            count = dfs(node.left, max(node.val, maximum), count)

            return count
        
        c = dfs(root, -101, 0)
        return c