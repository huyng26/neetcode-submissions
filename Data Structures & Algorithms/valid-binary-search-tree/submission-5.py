# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#all values on left tree must be smaller than the current node value
# all values on right tree must be larger than the current node value
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return False
        interval = [float('-inf'), float('inf')]
        return self.helper(root, interval)

    def helper(self, root, interval):
        if not root:
            return True
        if root.val <= interval[0] or root.val >= interval[1]:
            return False
        #if traverse to left, update max of interval
        left_bound = min(interval[1], root.val)
        #if traverse to right, update min of interval
        right_bound = max(interval[0], root.val)
        return self.helper(root.left, [interval[0], left_bound]) and self.helper(root.right, [right_bound, interval[1]])