# Pattern: iterate through list via slow & fast pointers (match at non-first element => cycle)
# Time: O(n)
# Space: O(1)
# Mistakes: loop conditions (checking fast & fast.next)
# Revisit: yes

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Inputs: (possibly empty) linked list head
        # Outputs: true if cycle & false otherwise

        # Empty list check
        if not head:
            return False

        slow = head
        fast = head

        # Only check fast since moving faster than slow regardless (slow safe)
        while (fast and fast.next):
            # Increment first (avoid false positive at start)
            slow = slow.next
            fast = fast.next.next

            if (slow == fast):
                return True
        
        return False
