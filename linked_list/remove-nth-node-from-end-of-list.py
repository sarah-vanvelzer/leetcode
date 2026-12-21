# Pattern: count, iterate to correct spot, then skip over n-th element
# Time: O(n)
# Space: O(1)
# Mistakes: dummy node syntax
# Revisit: yes

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        # Inputs: singly-linked list & integer n
        # Outputs: list with n-th last node removed

        count = 0
        curr = head # Safe

        # Iterate through & get count
        while curr:
            curr = curr.next
            count += 1

        # Create dummy node (so every node has previous)
        dummy = ListNode(0, head)
        curr = dummy

        # Iterate to exact spot
        for _ in range(count - n):
            curr = curr.next
        
        # Skip over n-th element
        curr.next = curr.next.next
        return dummy.next