# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        # replace the deleting node's value with a value from its subtree as long (get the smallest value)
        

        if not root:
            return root

        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key< root.val:
            root.left =  self.deleteNode(root.left, key)
        else:
            # if either of subtree is null, just pick the other subtree
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
            else:
                # get minimum from right subtree
                cur = root.right
                # keep going down tree
                while cur.left:
                    cur = cur.left
                    # replace current value with the minimum
                root.val = cur.val
                 # delete that value from right subtree
                root.right = self.deleteNode(root.right, root.val)
            
        return root

