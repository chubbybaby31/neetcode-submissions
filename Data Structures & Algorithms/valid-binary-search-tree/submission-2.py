# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root: return True

        return self.isValid(root.left, -float('inf'), root.val) and self.isValid(root.right, root.val, float('inf'))
    
    def isValid(self, node, left, right):
        if not node: return True
        return left < node.val < right and self.isValid(node.left, left, node.val) and self.isValid(node.right, node.val, right)