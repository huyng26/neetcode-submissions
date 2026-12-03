# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        res = dummy
        while list1 and list2:
            val1 = list1.val 
            val2 = list2.val
            if val1 <= val2:
                dummy.next = ListNode(val1)
                list1 = list1.next
            else:
                dummy.next = ListNode(val2)
                list2= list2.next
            dummy = dummy.next
        while list1:
            val = list1.val
            dummy.next = ListNode(val)
            dummy = dummy.next
            list1 = list1.next
        while list2:
            val = list2.val
            dummy.next = ListNode(val)
            dummy = dummy.next
            list2 = list2.next
        return res.next