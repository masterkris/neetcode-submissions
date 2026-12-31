class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        seen = set()
        dirs = [[-1,0], [1,0], [0,1], [0,-1]]
        maxArea = 0

        def bfs(r, c):
            seen.add((r, c))
            q.append((r, c))
            area = 0

            while q:
                r, c = q.popleft()
                area += 1

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in seen:
                        q.append((nr, nc))
                        seen.add((nr, nc))

            return area
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in seen:
                    maxArea = max(maxArea, bfs(r, c))
        
        return maxArea

