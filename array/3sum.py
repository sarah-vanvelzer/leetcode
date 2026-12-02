# Pattern: track first element, with two pointers
# Time: O(n^2) (about n for each index i)
# Space: O(n) (for sort)
# Mistakes: backward-looking indices
# Revisit: yes

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # Inputs: list of numbers
        # Outputs: list of unique tuples that sum to 0
        nums.sort()

        i = 0
        tuples = []

        while i < len(nums)-2:
            # look backwards so don't skip valid pairs
            if i > 0 and nums[i] == nums[i-1]:
                i += 1
                # jump back to top of loop
                continue
            
            left = i+1
            right = len(nums)-1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    tuples.append([nums[i], nums[left], nums[right]])
                    left += 1
                    # backward-looking skips
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                    right -= 1
                    while left < right and nums[right] == nums[right+1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
            
            i += 1
        
        return tuples