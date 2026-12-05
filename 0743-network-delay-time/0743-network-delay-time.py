class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        
        graph = defaultdict(list)

        for start, end, weight in times:
            graph[start].append((end, weight))
        
        best_weight = {k: 0}

        import heapq
        heap = [(0, k)]

        while heap:
            dist, node = heapq.heappop(heap)
            if dist > best_weight[node]:
                continue

            for nei, weight in graph[node]:
                new_weight = dist + weight
                if new_weight < best_weight.get(nei, float("inf")):
                    best_weight[nei] = new_weight
                    heapq.heappush(heap, (new_weight, nei))

        return max(best_weight.values()) if len(best_weight) == n else -1