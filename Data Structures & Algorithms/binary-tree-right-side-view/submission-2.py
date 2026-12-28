# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []

        q = collections.deque([root])
        output = [root.val]
        while len(q) > 0:
            layer_length = len(q)
            for i in range(layer_length):
                node = q.popleft()
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            if len(q) > 0:
                output.append(q[-1].val)
        
        return output