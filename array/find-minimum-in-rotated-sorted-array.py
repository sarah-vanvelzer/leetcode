# Pattern: use left & right ptrs, shrink list by half each time
# Time: O(log n)
# Space: O(1)
# Mistakes: use pointers instead of recopying into list
# Revisit: yes

class Solution:
    def findMin(self, nums: list[int]) -> int:
        # Inputs: rotated sorted array
        # Outputs: minimum number in array

        # Idea: O(log n) indicates we need to halve list

        # Init
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        
        return nums[left]