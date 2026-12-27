# Pattern: use queue (adding children & iterating through will non-empty)
# Time: O(n)
# Space: O(n)
# Mistakes: queue intuition
# Revisit: yes

from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        # Inputs: binary tree
        # Outputs: list of lists representing each level of the tree

        # Base case
        if not root:
            return []

        q = deque()
        level_order = [] # init list

        q.append(root) # Add first node

        # Iterate through will queue non-empty
        while q:
            level = [] # Init level list to be empty

            for _ in range(len(q)):
                node = q.popleft() # Pop first element
                level.append(node.val)
                
                # Add children to queue
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            
            level_order.append(level)

        return level_order