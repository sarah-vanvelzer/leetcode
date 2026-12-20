# Pattern: sort by start time, then confirm end less than next start
# Time: O(nlogn) (sorting)
# Space: O(n) (sorting)
# Mistakes: knowing lambda function to sort by attribute
# Revisit: yes

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # Inputs: list of intervals
        # Outputs: true if none overlap, false otherwise

        # Sort interval list by start time
        intervals.sort(key=lambda x: x.start)

        for i in range(len(intervals)-1):
            if intervals[i].end > intervals[i+1].start:
                return False
        
        return True
