# Pattern: upon overlapping intervals, delete the one with longer endpoint
#   (more potential to overlap)
# Time: O(nlog n) (sorting)
# Space: O(n) (sorting)
# Mistakes: inutition regarding what to delete
# Revisit: yes

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # Inputs: list of intervals
        # Outputs: min number to be deleted so that none overlap

        # Sort intervals by start time
        intervals.sort(key = lambda x: x[0])
        # Init starting end value
        end = intervals[0][1]
        deleted = 0

        for interval in intervals[1:]:
            # If start time less than end, overlap
            if interval[0] < end:
                deleted += 1
                if interval[1] < end:
                    end = interval[1]
            # If not overlapping, increment end to end of current interval
            else:
                end = interval[1]
        
        return deleted
