# Pattern: swap left & right children recursively
# Time: O(n)
# Space: O(n) (recursion calls to stack)
# Revisit: no

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        # Inputs: binary tree
        # Outputs: inverted binary tree (left & right children swapped)

        # Stop recursion when root is empty
        if not root:
            return None
        
        temp = root.left
        root.left = root.right
        root.right = temp

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root