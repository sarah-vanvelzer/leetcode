# Pattern: use heap to keep track of distinct room end times
# Time: O(nlogn) (sorting)
# Space: O(n) (sorting + heap)
# Mistakes: intuition regarding heap usage
# Revisit: yes

import heapq

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # Inputs: list of meeting times
        # Outputs: minimum number of ROOMS needed to prevent conflict

        if not intervals:
            return 0

        # Sort intervals based on start time
        intervals.sort(key = lambda x: x.start)
        end_times = [] # Min-oriented heap

        # Add first end time to heap
        heapq.heappush(end_times, intervals[0].end)

        for interval in intervals[1:]: # Iterate through elements from 1+
            if interval.start >= end_times[0]:
                heapq.heappop(end_times) # Remove from end_times if no conflict

            # Add new end time
            heapq.heappush(end_times, interval.end)
        
        return len(end_times)

        