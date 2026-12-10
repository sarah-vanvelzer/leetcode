# Pattern: recurse through subtrees to get max
# Time: O(n) (visits every node)
# Space: O(h)/O(n) (recursion calls on stack)
# Mistakes: ensure base case is root & not root.val (crashes on empty)
# Revisit: yes

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        # Inputs: binary tree
        # Outputs: maximum depth

        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
        