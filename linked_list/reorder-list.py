# Pattern: use slow/fast ptrs to split list in half, reverse second half, then merge
# Time: O(n)
# Space: O(1)
# Mistakes: reversing & merging linked lists
# Revisit: yes

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        # Inputs: linked list
        # Outputs: reordered list (12345 -> 15243)

        # Use fast & slow ptrs to divide list
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next # Ptr to second half of list
        slow.next = None # Properly splitting list in half

        # Reverse second half of list
        prev = None
        while second: # Iterate starting at second (start point of second half)
            temp = second.next # Save NEXT node
            second.next = prev # Make next node the one before
            prev = second # Make node before our current node
            second = temp # Make current node the next node
        
        # Merge the two halves
        first = head
        second = prev # Start of reversed second list
        # Second half is (possibly) shorter
        while second:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2
