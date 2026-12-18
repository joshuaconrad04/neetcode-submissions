"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        intervals = sorted(intervals, key=lambda a:a.start)

        min_heap = []

        res = 0

        for interval in intervals:
            
            if not min_heap:
                heapq.heappush(min_heap, interval.end)
                res = max(res, len(min_heap))
                continue
            
            while min_heap and min_heap[0]<=interval.start:
                heapq.heappop(min_heap)
            heapq.heappush(min_heap, interval.end)
            res = max(res, len(min_heap))

        return res

        