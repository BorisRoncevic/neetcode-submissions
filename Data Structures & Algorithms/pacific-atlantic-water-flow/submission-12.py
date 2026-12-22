from collections import deque
from typing import List

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        p_deq = deque()
        p_set = set()

        a_deq = deque()
        a_set = set()

        rows, cols = len(heights), len(heights[0])

        for i in range(cols):
            p_deq.append((0, i))
            p_set.add((0, i))

        for i in range(1, rows):
            p_deq.append((i, 0))
            p_set.add((i, 0))

        for i in range(rows):
            a_deq.append((i, cols - 1))
            a_set.add((i, cols - 1))

        for i in range(cols - 1):
            a_deq.append((rows - 1, i))
            a_set.add((rows - 1, i))

        def get_cords(q, seen):
            while q:
                i, j = q.popleft()

                for i_d, j_d in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    r, c = i_d + i, j_d + j

                    if (0 <= r < rows and
                        0 <= c < cols and
                        heights[r][c] >= heights[i][j] and
                        (r, c) not in seen):

                        seen.add((r, c))
                        q.append((r, c))

            return seen

        a = get_cords(p_deq, p_set)
        b = get_cords(a_deq, a_set)

        return [list(coord) for coord in a.intersection(b)]