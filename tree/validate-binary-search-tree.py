# Pattern: check each node with its own respective max/min
# Time: O(n)
# Space: O(n)
# Mistakes: intuition regarding isValid function
# Revisit: yes

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # Going left adjusts max, going right adjusts min
    def isValid(self, root: TreeNode, minn: int, maxx: int) -> bool:
        # Inputs: node with relative min/max values
        # Outputs: true if within bounds & false otherwise

        # Base case
        if not root:
            return True
        elif root.val <= minn or root.val >= maxx:
            return False
        else: # Call on children
            return self.isValid(root.left, minn, root.val) and self.isValid(root.right, root.val, maxx)

    def isValidBST(self, root: TreeNode | None) -> bool:
        # Inputs: a binary tree
        # Outputs: true if valid BST, false otherwise

        return self.isValid(root, float('-inf'), float('inf'))
        