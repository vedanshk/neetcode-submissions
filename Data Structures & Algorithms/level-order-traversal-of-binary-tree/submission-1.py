from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if root is None:
            return[]
        result =  []

        q = deque([root])

        while len(q) > 0:
            level = []
            for i in range(len(q)):
                front = q.popleft()
                level.append(front.val)
                if  front.left:
                    q.append(front.left)
                if front.right:
                    q.append(front.right)
            
            result.append(level)

        return result
                



        