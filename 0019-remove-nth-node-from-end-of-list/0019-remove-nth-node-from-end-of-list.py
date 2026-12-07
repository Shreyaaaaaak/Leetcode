# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0,head)
        leader = dummy 
        trailer = dummy
        for _ in range(n):
            leader = leader.next
        while leader.next:
            leader = leader.next
            trailer = trailer.next
        trailer.next = trailer.next.next
        return dummy.next        

        