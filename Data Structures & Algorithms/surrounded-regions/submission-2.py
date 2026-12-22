from collections import deque
from typing import List

class Solution:
    def solve(self, board: List[List[str]]) -> None:

        q = deque()
        seti = set()

        rows, cols = len(board), len(board[0])

        # Gornji red
        for j in range(cols):
            if board[0][j] == "O":
                q.append((0, j))
                seti.add((0, j))

        # Lijeva kolona
        for i in range(1, rows):
            if board[i][0] == "O":
                q.append((i, 0))
                seti.add((i, 0))

        # Desna kolona
        for i in range(1, rows):
            if board[i][cols - 1] == "O":
                q.append((i, cols - 1))
                seti.add((i, cols - 1))

        # Donji red
        for j in range(1, cols - 1):
            if board[rows - 1][j] == "O":
                q.append((rows - 1, j))
                seti.add((rows - 1, j))

        # Pronalazimo sve sigurne O
        def bfs(q, seti):
            while q:
                i, j = q.popleft()

                for i_d, j_d in [(1,0), (-1,0), (0,1), (0,-1)]:
                    r, c = i + i_d, j + j_d

                    if (0 <= r < rows and
                        0 <= c < cols and
                        (r, c) not in seti and
                        board[r][c] == "O"):

                        q.append((r, c))
                        seti.add((r, c))

        bfs(q, seti)

        # Sve nezaštićene O pretvaramo u X
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O" and (i, j) not in seti:
                    board[i][j] = "X"