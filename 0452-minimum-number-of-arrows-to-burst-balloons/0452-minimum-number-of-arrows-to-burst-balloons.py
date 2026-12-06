class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        
        points.sort(key = lambda x: (x[0], x[1]))
        res = 0

        for i in range(len(points)):
            if i == 0:
                prev_end = points[0][1]
                res += 1
            else:
                if prev_end >= points[i][0]:
                    prev_end = min(prev_end, points[i][1])
                else:
                    prev_end = points[i][1]
                    res += 1

        return res