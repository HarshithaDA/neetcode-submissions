# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # cannot rob adjacent nodes
        # rob maximum from tree - 2 cases, with root & without root
        # dfs solution
        # for every node, return pair of values -> (whats the max profit we get here including this node, whats the max profit we get here excluding this node) 
        # once we get to the root, return the max of the 2 values

# for every node,
# withroot = current node value + left and right subtree's without root values - [1] pair
# withoutroot = max(left subtree pair) + max(right subtree pair) 

        # returns pair of values : [withRoot, withoutRoot]
        def dfs(root):
            if not root:
                return [0,0]

            # max we can rob from left subtree
            leftPair = dfs(root.left)
            # max we can rob from right subtree
            rightPair = dfs(root.right)

            # withroot
            withRoot = root.val + leftPair[1] + rightPair[1]
            # withoutroot
            withoutRoot = max(leftPair) + max(rightPair)

            return [withRoot, withoutRoot]

        # dfs function returns pair of values - we want the max of it
        return max(dfs(root))







