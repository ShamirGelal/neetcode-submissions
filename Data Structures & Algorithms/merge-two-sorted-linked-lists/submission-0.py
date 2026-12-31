# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # if list1 is null return list2
        if (list1 == None):
            return list2
        # if list2 is null return list1
        if (list2 == None):
            return list1
        #create a new linkedlist that will store both
        list3 = ListNode()
        head = list3

        #create temp pointers to OG lists
        temp1 = list1
        temp2 = list2

        while (temp1 is not None and temp2 is not None):
            #compare the 2 nodes and add the smaller node to list3
            if (temp2.val > temp1.val):
                #add list1
                copy = ListNode(temp1.val)
                list3.next = copy
                list3 = list3.next
                temp1 = temp1.next
            else:
                #add list 2
                copy = ListNode(temp2.val)
                list3.next = copy
                list3 = list3.next
                temp2 = temp2.next

        #if temp1 is empty add temp2
        if (temp1 is None):
            list3.next = temp2

        if (temp2 is None):
            list3.next = temp1



        return head.next
        