"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        #sort intervals
        intervals = sorted(intervals, key = lambda i:i.start)
        min_heap = []
        res = 0
        current_meetings=0
        for interval in intervals:
            #can we remove any meetings from the min heap and update the current_meetins as a result
            while min_heap and min_heap[0]<=interval.start:
                heapq.heappop(min_heap)
                current_meetings -= 1
            #fill room of ready meeting
            heapq.heappush(min_heap, interval.end)
             #add end time to minheap 
            #increment curr meetings
            current_meetings+=1
            #possible update
            res = max(current_meetings, res)
        
        return res

        


                                                                                                              