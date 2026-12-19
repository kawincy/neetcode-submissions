# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root: return []
        result = []
        stack = []
        last = None
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            top = stack[-1]
            if top.right and not last == top.right:
                node = top.right
            else:
                result.append(top.val)
                last = stack.pop()
        return result
                