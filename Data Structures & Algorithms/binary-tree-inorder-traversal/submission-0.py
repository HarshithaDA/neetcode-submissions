# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # res = []

        # def inorder(root):
        #     if not root:
        #         return 
        #     inorder(root.left)
        #     res.append(root.val)
        #     inorder(root.right)

        # inorder(root)
        # return res


        # stack implementaiton
        # keep pushing till theres no more left node, then start popping from stack and add to result, then check right subtree - if nothing, then pop next value from stack - add to result - check right subtree
        res = []
        stack = []
        cur = root

        while cur or stack:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            res.append(cur.val)
            cur = cur.right

        return res
