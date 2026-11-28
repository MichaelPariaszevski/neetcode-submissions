"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root: 
            return None
            
        queue = [root]
        head = root

        while queue: 
            level_arr = queue
            index = 0
            while index < len(level_arr) - 1: 
                level_arr[index].next = level_arr[index + 1]
                index += 1
            level_arr[index].next = None

            queue = []
            for node in level_arr: 
                if node.left is not None: 
                    queue.append(node.left)
                if node.right is not None: 
                    queue.append(node.right)

        return head

        