# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        return self.recursive(p, q)
    
    def recursive(self, p, q):
        if (not p and q) or (not q and p): return False
        if (not p and not q): return True
        if p.val != q.val: return False

        left = self.recursive(p.left, q.left)
        right = self.recursive(p.right, q.right)

        return left and right