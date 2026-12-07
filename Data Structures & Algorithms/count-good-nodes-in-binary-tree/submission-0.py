# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# maybe use dfs? compare the current node with its parent? -> we need to pass the parent value down the tree?
# need a way to track the parent value of a given node, at a particular node, compare it with all its parent? 
# maybe only need to track the maximum value along a given path? 
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        return self.helper(root, root.val)

    def helper(self, root, val):
        #base case
        if not root:
            return 0 
        res = 0
        #check if the condition hold for current node
        if root.val >= val:
            res = 1
        #update max
        curr_max = max(root.val, val)
        #dfs
        left = self.helper(root.left, curr_max)
        right = self.helper(root.right, curr_max)
        return res + left + right