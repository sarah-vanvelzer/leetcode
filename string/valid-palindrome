# Pattern: two pointers to track different points
# Time: O(n)
# Space: O(1)
# Mistakes: ensuring indices in range (put into while loop condition)
# Revisit: yes

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Inputs: a string
        # Outputs: true if palindrome & false otherwise

        left = 0
        right = len(s)-1

        while left < right:
            # increment left & right until alphanumeric (with no overlap)
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            
            if not s[left].upper() == s[right].upper():
                return False
            
            left += 1
            right -= 1
        
        return True
