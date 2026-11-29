# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        stack: List[TreeNode | Literal[")"]] = [root]

        result_str = ""

        while stack: 
            curr = stack.pop(-1)
            if curr == ")": 
                result_str += ")"
            else: 
                result_str += f"({curr.val}"
                if curr.right and curr.left: 
                    stack.append(")")
                    stack.append(curr.right)
                    stack.append(")")
                    stack.append(curr.left)
                elif curr.right: 
                    stack.append(")")
                    stack.append(curr.right)
                    result_str += "()"
                elif curr.left: 
                    stack.append(")")
                    stack.append(curr.left)

        return result_str[1:]

        # (7(2()(4))(9)




        