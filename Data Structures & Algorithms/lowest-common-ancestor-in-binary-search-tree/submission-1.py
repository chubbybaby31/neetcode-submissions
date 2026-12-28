# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        dq = collections.deque([root])
        node = root
        while not node is p:
            if p.val < node.val: node = node.left
            else: node = node.right
            dq.append(node)
        
        node = root
        prev = None
        while not node is q:
            if len(dq) == 0: return prev
            curr = dq.popleft()
            if not curr is node: return prev;
            prev = curr
            if q.val < node.val: node = node.left
            else: node = node.right
        
        if len(dq) == 0: return prev
        curr = dq.popleft()
        if not curr is node: return prev;
        
        return q
        


