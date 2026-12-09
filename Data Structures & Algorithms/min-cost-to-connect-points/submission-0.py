class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int: 
        n = len(points)
        heap = [(0, 0)]
        visit = set()
        total = 0

        while len(visit) < n:
            cost, i = heapq.heappop(heap)
            if i in visit:
                continue
            total += cost
            visit.add(i)

            xi, yi = points[i]
            for j in range(n):
                if j not in visit:
                    xj, yj = points[j]
                    cost = abs(xi - xj) + abs (yi - yj)
                    heapq.heappush(heap, (cost, j))

        return total