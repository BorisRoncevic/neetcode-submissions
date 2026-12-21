from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        time = 0
        fresh = 0

        rows = len(grid)
        cols = len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1

                if grid[r][c] == 2:
                    q.append((r, c))

        while q and fresh > 0:

            for i in range(len(q)):
                r, c = q.popleft()

                directions = [
                    (r + 1, c),  # Dole
                    (r - 1, c),  # Gore
                    (r, c + 1),  # Desno
                    (r, c - 1)   # Lijevo
                ]

                for row, col in directions:
                    if (
                        row < 0 or row >= rows or
                        col < 0 or col >= cols or
                        grid[row][col] != 1
                    ):
                        continue

                    grid[row][col] = 2
                    q.append((row, col))
                    fresh -= 1

            time += 1

        return time if fresh == 0 else -1