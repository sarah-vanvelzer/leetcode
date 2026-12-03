# Pattern: use two ptrs to track max width, only progress shorter
# Time: O(n)
# Space: O(1)
# Mistakes: moving both ptrs instead of just shorter
# Revisit: yes

class Solution:
    def maxArea(self, height: list[int]) -> int:
        # Inputs: array of heights
        # Outputs: integer of max area of water between two heights

        left = 0
        right = len(height)-1

        max_area = 0

        while left < right:
            curr_area = min(height[left], height[right]) * (right-left)
            if curr_area > max_area:
                max_area = curr_area
            
            # since width is shrinking, the only way to find greater area
            #   is by finding taller height (so move past shorter pointer)
            if height[left] < height[right]:
                    left += 1
            else:
                right -= 1
        
        return max_area
        