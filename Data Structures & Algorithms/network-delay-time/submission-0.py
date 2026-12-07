class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = {i: [] for i in range(1, n + 1)}
        for u, v, t in times:
            edges[u].append((v, t))

        heap = [(0, k)]
        visit = set()
        t = 0

        while heap:
            time, node = heapq.heappop(heap)
            if node in visit:
                continue
            visit.add(node)
            t = max(t, time)
            for neighbor, w in edges[node]:
                if neighbor not in visit:
                    heapq.heappush(heap, (time + w, neighbor))

        return t if len(visit) == n else -1