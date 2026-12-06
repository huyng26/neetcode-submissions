# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# use bfs to store all the nodes of each level
# the rightmost one is just the last element of the current level
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        res = []
        nodes = self.bfs(root)
        for level in nodes:
            res.append(level[-1])
        return res 

    def bfs(self, root):
        if not root:
            return []
        nodes = []
        queue = deque([root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            nodes.append(level)
        return nodes