# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        goods = 0
        stack = [(root, -101)] #min val is -100
        while stack:
            curr, maxVal = stack.pop()
            if not curr: continue
            if curr.val >= maxVal:
                goods += 1

                stack.append((curr.left, curr.val))
                stack.append((curr.right, curr.val))
            else:
                stack.append((curr.left, maxVal))
                stack.append((curr.right, maxVal))
        return goods