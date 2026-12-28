# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        _, longest_path = self.recursive(root, 0)
        return longest_path - 1
    
    def recursive(self, node, longest_path):
        if not node: return 0, 0

        pl, llp = self.recursive(node.left, longest_path)
        pr, rlp = self.recursive(node.right, longest_path)

        longest_path = max(longest_path, pl + pr + 1, rlp, llp)
        path = max(pl, pr) + 1
        return path, longest_path