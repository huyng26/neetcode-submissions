"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
# why dont just traverse the linked list and just copy each node? -> because pointing the random node on dummy will point back to 
# the original linked list
class Solution:
    # two pass, one pass to map old node to new node, second pass to point the random node to the correct nodes belong to the copy
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)
        old_to_new = {None: None}
        curr_old = head
        #first pass
        while curr_old:
            new_node = Node(curr_old.val)
            old_to_new[curr_old] = new_node
            curr_old = curr_old.next
        # print(old_to_new)
        #second pass
        curr_old = head
        while curr_old:
            curr_new = old_to_new[curr_old]
            curr_new.next = old_to_new[curr_old.next]
            curr_new.random = old_to_new[curr_old.random]
            curr_old = curr_old.next
        return old_to_new[head]
        

