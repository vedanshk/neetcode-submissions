# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        
        if not root:
            return TreeNode(val)

        if root.val < val:
            if root.right  is None:
                node = TreeNode(val)
                root.right = node
            else:
                self.insertIntoBST(root.right , val)
        if root.val > val:
            if root.left is None:
                node = TreeNode(val)
                root.left = node
            else:
                self.insertIntoBST(root.left , val)
        
        return root

        