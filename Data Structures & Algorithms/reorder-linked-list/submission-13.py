# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        fast = head.next
        slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        
        prev, cur = None, slow

        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur 
            cur = nxt

        p1 = head
        p2 = prev

        while p1 and p2:
            nxt1 = p1.next
            nxt2 = p2.next
            p1.next = p2
            p2.next = nxt1
            p1 = nxt1
            p2 = nxt2
      