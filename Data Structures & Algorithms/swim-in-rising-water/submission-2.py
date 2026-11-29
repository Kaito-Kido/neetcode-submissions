class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        adjList = defaultdict(list)
        visited = set()
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        n = len(grid)

        for r in range(n):
            for c in range(n):
                elevation = grid[r][c]
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= n or nc < 0 or nc >= n:
                        continue

                    adjList[elevation].append((nr, nc))

        heap = [(grid[0][0], grid[0][0])]
        costgrid = [[float("inf")] * n for _ in range(n)]
        costgrid[0][0] = grid[0][0]

        while heap:
            cost, node = heapq.heappop(heap)

            if node in visited:
                continue

            visited.add(node)

            if node == grid[n-1][n-1]:
                return cost

            for nr, nc in adjList[node]:
                if grid[nr][nc] in visited:
                    continue

                newcost = max(cost, grid[nr][nc])

                if newcost < costgrid[nr][nc]:
                    costgrid[nr][nc] = newcost
                    heapq.heappush(heap, (newcost, grid[nr][nc]))

        return costgrid[n-1][n-1]