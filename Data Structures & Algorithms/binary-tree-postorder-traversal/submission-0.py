# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        stack = [root]
        res = []
        visited = [False]

        # left -> right -> root
        # add root to stack first then add right subtree value then do left
        # only add the node to the resul the second time we visit it - set a visit for this

        while stack:
            cur = stack.pop()
            v = visited.pop()

            if cur:
                # if its visited, then add it
                if v:
                    res.append(cur.val)
                # if its not visited, append to stack, mark visited to true, add its 2 children to stack right first then left
                # left is last in stack and first one to pop
                else:
                    stack.append(cur)
                    visited.append(True)
                    stack.append(cur.right)
                    visited.append(False)
                    stack.append(cur.left)
                    visited.append(False)
            
        return res


        