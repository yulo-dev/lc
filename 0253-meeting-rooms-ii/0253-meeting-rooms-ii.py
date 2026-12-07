class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:

        intervals.sort(key = lambda x: (x[0], x[1]))
        res = 0
        import heapq
        heap = []

        for i in range(len(intervals)):
            if heap and heap[0] <= intervals[i][0]:
                heapq.heappop(heap)
                heapq.heappush(heap, intervals[i][1])
            else:
                heapq.heappush(heap, intervals[i][1])
                res += 1

        return res


