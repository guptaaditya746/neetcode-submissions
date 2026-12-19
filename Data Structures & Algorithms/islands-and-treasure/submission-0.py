from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        INF = 2147483647

        # Phase 1: Find all treasures
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i, j))

        direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # Phase 2: Multi-source BFS
        while q:
            r, c = q.popleft()

            for dr, dc in direction:
                nr = r + dr
                nc = c + dc

                # Skip out-of-bound neighbors
                if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
                    continue

                # Skip obstacles, treasures and visited cells
                if grid[nr][nc] != INF:
                    continue

                # Update the neighbor's distance
                grid[nr][nc] = grid[r][c] + 1

                # Add the neighbor to the queue
                q.append((nr, nc))