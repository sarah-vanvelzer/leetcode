# Pattern: push onto stack, pop to reverse
# Time: O(n)
# Space: O(n)
# Mistakes: dummy/curr syntax
# Revisit: yes

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        stack = []

        while head:
            stack.append(head.val)
            head = head.next
        
        dummy = ListNode()
        curr = dummy
        for i in range(len(stack)):
            curr.next = ListNode(stack.pop())
            curr = curr.next

        return dummy.next