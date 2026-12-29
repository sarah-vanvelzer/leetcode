# Pattern: track intervals based on cases, expand with min/max
# Time: O(n)
# Space: O(n)
# Mistakes: intuition + final append
# Revisit: yes

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        # Inputs: array of non-overlapping intervals sorted by start time, new interval to insert
        # Outputs: array of intervals with new interval inserted
        
        # Three cases: (1) entirely before interval
        #   (2) entirely after interval
        #   (3) intersects (take min/max of endpoints)

        result = []

        for i in range(len(intervals)):
            # Case 1: entirely before current interval
            if newInterval[1] < intervals[i][0]:
                result.append(newInterval)
                return result + intervals[i:]
            # Case 2: entirely after current interval
            elif intervals[i][1] < newInterval[0]:
                result.append(intervals[i])
            # Case 3: intersects
            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]
            
        result.append(newInterval) # Final append (new interval only added in case 1 otherwise)
        
        return result