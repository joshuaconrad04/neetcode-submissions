"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        intervals = sorted(intervals, key = lambda i:i.start)
        
        def is_conflict(c,i):
            if c.end>i.start and i.end>c.start:
                return True
            return False
        if not intervals:
            return True
        curr_interval = intervals[0]
        for i,interval in enumerate(intervals):
            if i==0:
                continue
            if is_conflict(curr_interval, interval):
                return False
            curr_interval = interval
        return True
