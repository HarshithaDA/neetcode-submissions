# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:

        if not root:
            return None

        root.right = self.removeLeafNodes(root.right, target)
        root.left = self.removeLeafNodes(root.left, target)

        # its a leaf node and the value is equal to target - set to null - ie delete the node
        if not root.right and not root.left and root.val == target :
            return None

        # its not a leaf node - return original node
        return root

        