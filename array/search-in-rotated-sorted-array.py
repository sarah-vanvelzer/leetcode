 # Pattern: one half of array must be sorted
# Time: O(log n) (halving array)
# Space: O(1)
# Mistakes: intuition + computing middle index as adjustment to left
# Revisit: yes

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Inputs: sorted array of integers (possibly) left rotated & target intenger
        # Outputs: index of target integer, or -1 if not in array

        # Idea: O(log n) means half the array
        
        left = 0
        right = len(nums) - 1

        while left <= right:
            middle = left + (right - left) // 2
            if nums[middle] == target:
                return middle
            
            # Check which half is sorted
            if nums[left] <= nums[middle]: # Left half sorted
                if nums[left] <= target < nums[middle]: # Search left
                    right = middle - 1
                else: # Search right
                    left = middle + 1
            else: # Right half sorted
                if nums[right] >= target > nums[middle]: # Search right
                    left = middle + 1
                else: # Search left
                    right = middle - 1

        # No match found 
        return -1
