# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isEvenOddTree(self, root: Optional[TreeNode]) -> bool:
        queue: List[TreeNode] = [root]
        curr_level: int = 0

        while queue: 
            val_arr: List[int] = [node.val for node in queue]
            even_level: bool = curr_level % 2 == 0

            for i in range(len(val_arr)): 
                if even_level: 
                    if val_arr[i] % 2 != 1 or (i + 1 < len(val_arr) and val_arr[i + 1] <= val_arr[i]): 
                        return False
                else: 
                    if val_arr[i] % 2 != 0 or (i + 1 < len(val_arr) and val_arr[i + 1] >= val_arr[i]): 
                        return False

            new_queue = []

            for node in queue: 
                if node.left is not None: 
                    new_queue.append(node.left)
                if node.right is not None: 
                    new_queue.append(node.right)

            curr_level += 1
            queue = new_queue

        return True





        