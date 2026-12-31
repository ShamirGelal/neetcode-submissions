# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if (head is None):
            return head
        temp = head
        left = None
        right = temp.next
        

        while (right is not None):
            temp.next = left
            left = temp
            temp = right
            right = right.next
        temp.next = left
        return temp