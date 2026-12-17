# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        prev = dummy
        dummy.next = head
        while prev.next and prev.next.next:
            #pointing
            fir = prev.next
            sec = prev.next.next

            #swaping
            fir.next = sec.next
            sec.next = fir
            prev.next = sec

            # move prev forward
            prev = fir
        return dummy.next



