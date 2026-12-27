# Pattern: depth-first search, while decrementing count
# Time: O(n)
# Space: O(n)
# Mistakes: intuition regarding DFS (making helper function)
# Revisit: yes

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        # Inputs: binary search tree
        # Outputs: k-th smallest element

        # Init count & answer as lists (to act as global variables)
        count = [k]
        ans = [0]

        # Define DFS function for individual node
        def dfs(root: TreeNode | None) -> None:
            # If empty, just return
            if not root:
                return
            
            # Otherwise process left subtree, then root, then (conditionally) right subtree
            dfs(root.left)

            # If count is 1, found our element
            if count[0] == 1:
                ans[0] = root.val
        
            count[0] -= 1
            # If last element wasn't the k-th smallest, then search right subtree
            if count[0] > 0:
                dfs(root.right)

        dfs(root)

        return ans[0]