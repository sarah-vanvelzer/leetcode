# Pattern: get total sum & subtracted observed
# Time: O(n)
# Space: O(1)
# Revisit: no

class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # Inputs: list of numbers with all but 1 number in [0..n]
        # Outputs: missing number

        n = len(nums)
        total = 0

        for num in nums:
            total += num
        
        return n*(n+1)//2 - total
        