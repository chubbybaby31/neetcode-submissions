# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = 0
        return self.inOrder(root, k)
    
    def inOrder(self, node, k):
        if not node: return None

        left = self.inOrder(node.left, k)
        if left is not None: return left

        self.count += 1
        if self.count == k: return node.val

        return self.inOrder(node.right, k)


    