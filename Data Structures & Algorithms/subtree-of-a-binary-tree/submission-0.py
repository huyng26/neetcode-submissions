# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#idea: check all starting node of the root and compare its current tree with the subroot structure
class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # base cases
        # if not subRoot:
        #     return True
        if not root:
            return False
        
        #check if current root == subRoot 
        if self.sameTree(root, subRoot):
            return True
        #DFS traverse
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def sameTree(self, p, q):
        if not p and not q:
            return True
        if not p or not q: 
            return False

        return p.val == q.val and self.sameTree(p.left, q.left) and self.sameTree(p.right, q.right)