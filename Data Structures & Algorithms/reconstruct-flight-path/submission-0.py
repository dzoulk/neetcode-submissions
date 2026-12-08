class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = {}
        for src, dest in tickets:
            if src not in graph:
                graph[src] = []
            heapq.heappush(graph[src], dest)

        route = []
        def dfs(airport: str) -> str:
            while airport in graph and graph[airport]:
                next_dst = heapq.heappop(graph[airport])
                dfs(next_dst)
            route.append(airport)
        dfs("JFK")

        return route[::-1]