from subtree_of_another_tree import Solution
from subtree_of_another_tree import TreeNode

root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2, TreeNode(0))), TreeNode(5))
subroot = TreeNode(4, TreeNode(1), TreeNode(2))
solution = Solution()
truth = solution.isSubtree(root, subroot)
print(truth)

root2 = TreeNode(2, TreeNode(4, TreeNode(1), TreeNode(2)))
truth2 = solution.isSubtree(root2, subroot)
print(truth2)

root3 = TreeNode(1, TreeNode(1))
subroot3 = TreeNode(1)
truth3 = solution.isSubtree(root3, subroot3)
print(truth3)