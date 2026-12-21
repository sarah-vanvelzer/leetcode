# Pattern: if not same length or different vals, return false, otherwise recurse on subtrees
# Time: O(n)
# Space: O(n) (recursive calls to stack)
# Revisit: no

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Inputs: two binary trees p & q
        # Outputs: true if same tree & false otherwise

        if not p and not q:
            return True
        # If one ends before the other, not the same tree
        elif not p:
            return False
        elif not q:
            return False
        
        # Otherwise, compare values
        if p.val != q.val:
            return False
        
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)