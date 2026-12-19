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
        # constuct deep copy of linked list with null random pointers:
            # while doing this create old -> new map
        # do a second pass over orignal list and hash the random pointers
            # do random pointer assignment of the new list during this pass
        if not head: return None
        newHead = Node(head.val)
        old = head
        new = newHead

        oldToNew = {}
        oldToNew[old] = new
        oldToNew[None] = None


        while old.next: #pass 1
            old = old.next
            new.next = Node(old.val)
            new = new.next
            oldToNew[old] = new

        old = head
        new = newHead


        while old: #pass 2
            newRand = oldToNew[old.random]
            new.random = newRand
            old = old.next
            new = new.next

        return newHead