class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda x: (x[0], x[1]))
        res = 0 

        for i in range(len(intervals)):
            if i == 0:
                prev_start = intervals[0][0]
                prev_end = intervals[0][1]
            else:
                if prev_end > intervals[i][0]:
                    res += 1
                
                    prev_start = intervals[i][0]
                    prev_end = min(prev_end, intervals[i][1])
                
                else:
                    prev_start = intervals[i][0]
                    prev_end = intervals[i][1]

        return res