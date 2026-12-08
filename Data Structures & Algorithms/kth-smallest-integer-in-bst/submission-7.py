# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        idx=0
        res=None
        def dfs(root):
            nonlocal idx
            nonlocal res
            if not root:
                return
            dfs(root.left)
            idx+=1
            if idx == k:
                res = root
            dfs(root.right)
        dfs(root)
        return res.val