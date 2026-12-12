class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        edges = {i : [] for i in range(n)}
        for u, v, cst in flights:
            edges[u].append([v, cst])
        
        heap = [(0, src, 0)]
        stops = {}
        while heap:
            cost, city, stop = heapq.heappop(heap)
            if city == dst:
                return cost
            if stop == k + 1:
                continue
            if city in stops and stops[city] <= stop:
                continue
            stops[city] = stop
            for nxt, price in edges[city]:
                heapq.heappush(heap, (cost + price, nxt, stop + 1))

        return -1