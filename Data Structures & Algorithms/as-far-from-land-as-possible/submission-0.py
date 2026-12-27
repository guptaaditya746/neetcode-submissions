from collections import deque

class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        n = len(grid)
        q = deque()
        visited_cells = set()

        # Phase 1: Find all land cells
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    q.append((r, c))
                    visited_cells.add((r, c))

        # Phase 2: Handle all-land and all-water cases
        if not q or len(q) == n * n:
            return -1

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        distance = -1

        # Phase 3: Multi-source BFS
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    # Check boundaries
                    if nr < 0 or nr >= n or nc < 0 or nc >= n:
                        continue

                    # Check visited_cells
                    if (nr, nc) in visited_cells:
                        continue

                    # Mark as visited
                    visited_cells.add((nr, nc))

                    # Append to queue
                    q.append((nr, nc))

            distance += 1

        return distance