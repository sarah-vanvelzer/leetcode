# Pattern: track current max/min, update by multiplying in num
# Time: O(n)
# Space: O(1)
# Mistakes: tracking min
# Revisit: yes

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # Inputs: array of numbers
        # Outputs: largest product of subarray (i.e., consecutive)

        curr_max = 1
        curr_min = 1
        best = nums[0]

        for num in nums:
            temp_max = curr_max * num
            temp_min = curr_min * num

            curr_max = max(temp_max, num, temp_min)
            curr_min = min(temp_max, num, temp_min)

            best = max(best, curr_max)

        return best
