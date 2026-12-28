# Pattern: track recent interval, then overlapping & non-overlapping intervals
# Time: O(nlog n)
# Space: O(n)
# Revisit: yes

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # Inputs: list of intervals
        # Outputs: list of intervals with overlapping intervals merged

        # Sort by start time
        intervals.sort(key = lambda x: x[0])

        recent = intervals[0]
        merged = [recent]

        for interval in intervals[1:]:
            # If second interval starts before end & ends after
            if interval[0] <= recent[1] and interval[1] >= recent[1]:
                merged.pop() # Removes recent interval in O(n)
                recent = [recent[0], interval[1]]
                merged.append(recent)
            elif interval[0] > recent[1]: # Non-overlapping
                recent = interval
                merged.append(recent)
            # Otherwise recent stays unchanged
            # Only append to list if recent interval changed

        return merged