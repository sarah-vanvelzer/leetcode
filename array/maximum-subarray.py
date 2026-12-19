# Pattern: restart when current sum becomes negative
# Time: O(n)
# Space: O(1)
# Mistakes: intuition
# Revisit: yes

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # Inputs: array of numbers
        # Output: integer sum of largest subarray

        # Idea: stop counting when sum goes negative

        curr_sum = 0
        max_sum = nums[0] # For all-negative case

        for num in nums:
            if curr_sum < 0:
                curr_sum = num # Start over
            else:
                curr_sum += num
            
            max_sum = max(max_sum, curr_sum)

        return max_sum
