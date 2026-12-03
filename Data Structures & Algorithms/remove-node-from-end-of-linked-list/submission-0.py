# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        len_list = 0
        while curr:
            len_list += 1
            curr = curr.next
        
        dummy = ListNode(0, head)
        ptr = dummy
        for _ in range(len_list - n):
            ptr = ptr.next
        
        ptr.next = ptr.next.next
        return dummy.next