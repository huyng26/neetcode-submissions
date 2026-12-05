# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            #base case when reach leaf
            return True
        if p and q and p.val == q.val:
            #check for all the subtree starting from this node
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        else:
            #if not satisfy both conditions return false
            return False