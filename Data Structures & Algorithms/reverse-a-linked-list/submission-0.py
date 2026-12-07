# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return
        next = head.next
        if next == None:
            print("found end")
            return head
        else:
            print("found next")
            output = self.reverseList(head.next)
            next.next = head
            head.next = None
            return output