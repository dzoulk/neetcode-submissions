class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        visit = set()
        heap = [(grid[0][0], 0, 0)]
        t = 0

        while heap:
            height, r, c = heapq.heappop(heap)
            if (r, c) in visit:
                continue
            visit.add((r,c))
            t = max(t, height)
            if r == row - 1 and c == col - 1:
                return t

            for dr, dc in [(1,0) , (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < row and 0 <= nc < col and (nr, nc) not in visit:
                    heapq.heappush(heap, (grid[nr][nc], nr, nc))