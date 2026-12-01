# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None: 
            return None

        if root.val == key: 
            if root.left is None and root.right is None: 
                return None
            elif root.left is not None and root.right is not None: 
                right_most = root.left
                while right_most.right is not None: 
                    right_most = right_most.right
                right_most.right = root.right
                return root.left
            elif root.left is not None: 
                return root.left
            else: 
                return root.right

        if key < root.val: 
            left_result: Optional[TreeNode] = self.deleteNode(root.left, key)
            root.left = left_result
        else: 
            right_result: Optional[TreeNode] = self.deleteNode(root.right, key)
            root.right = right_result

        return root