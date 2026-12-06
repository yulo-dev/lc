class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        
        intervals.append(newInterval)
        intervals.sort(key = lambda x: (x[0], x[1]))
        res = []

        for i in range(len(intervals)):
            if i == 0:
                res.append(intervals[0])
            else:
                if res[-1][1] >= intervals[i][0]:
                    res[-1][1] = max(res[-1][1], intervals[i][1])
                else:
                    res.append(intervals[i])

        return res
