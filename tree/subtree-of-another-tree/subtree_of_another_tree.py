# Pattern: using or logic to recruse through subtrees (if not matching tree)
# Time: O(n * m)
# Space: O(n)
# Mistakes: use isSameTree function to figure out of tree is the same on matching values
# Revisit: yes

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Inputs: two binary trees
        # Outputs: true if the two binary trees are the same

        if not p and not q:
            return True
        elif not p or not q:
            return False
        elif p.val != q.val:
            return False
        else:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        # Inputs: two binary trees
        # Outputs: true if the second binary tree is a subroot of the first

        if not subRoot and not root: # Both trees are empty
            return True
        if not subRoot or not root: # One tree is empty
            return False
        
        if root.val != subRoot.val: # Check subtrees
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        elif self.isSameTree(root, subRoot):
            return True
        else: # Recurse through both root & subroot
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)