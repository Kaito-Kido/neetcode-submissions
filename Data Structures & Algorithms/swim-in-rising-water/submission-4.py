class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        direction = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        n = len(grid)
        def bfs(elevation):
            queue = deque()
            queue.append((0,0))
            visited = set()
            visited.add(grid[0][0])
            while queue:
                row, col = queue.popleft()
                if row == n - 1 and col == n - 1:
                    return True
                for r, c in direction:
                    nrow = row + r
                    ncol = col + c
                    if nrow < 0 or nrow == len(grid) or ncol < 0 or ncol == len(grid):
                        continue
                    if grid[nrow][ncol] in visited:
                        continue
                    if grid[nrow][ncol] > elevation:
                        continue
                    if nrow == n - 1 and ncol == n - 1:
                        return True
                    visited.add(grid[nrow][ncol])
                    queue.append((nrow, ncol))
            return False
        left = grid[0][0]
        right = 0
        for i in range(len(grid)):
            for j in range(len(grid)):
                right = max(right, grid[i][j])
        print(left, right)
        while left <= right:
            mid = left + (right - left)//2
            result = bfs(mid)
            print(result)
            if result:
                right = mid - 1
            else:
                left = mid + 1
        
        return left
        



                        