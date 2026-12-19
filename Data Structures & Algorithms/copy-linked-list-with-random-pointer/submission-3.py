"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old = head
        oldToNew = {None: None}
        while old:
            oldToNew[old] = Node(old.val)
            old = old.next

        old = head
        new = oldToNew[old]
        while old:
            new.next = oldToNew[old.next]
            new.random = oldToNew[old.random]
            old = old.next
            new = new.next
        return oldToNew[head]