"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        def merge_conflict(c, i):
            if c.end>i.start and i.end>c.start:
                return True
            return False
        intervals = sorted(intervals, key=lambda x:x.start)
        curr_interval = intervals[0]

        for i, interval in enumerate(intervals):
            if i == 0:
                continue
            
            if merge_conflict(curr_interval, interval):
                return False
            curr_interval = interval
            
        return True

        
        
        


