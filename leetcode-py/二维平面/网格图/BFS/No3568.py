from typing import List


class Solution:
    def minMoves(self, grid: List[str], energy: int) -> int:
        DIRS = (1, 0), (0, 1), (-1, 0), (0, -1)
        m, n = len(grid), len(grid[0])

        mask_id = [[0] * n for _ in range(m)]
        sx = sy = -1
        cnt_l = 0
        for i, row in enumerate(grid):
            for j, ch in enumerate(row):
                if ch == 'L':
                    mask_id[i][j] = 1 << cnt_l
                    cnt_l += 1
                elif ch == 'S':
                    sx, sy = i, j

        # (x, y, energy, l)
        visited = set()
        visited.add((sx, sy, energy, 0))

        q = [(sx, sy, energy, 0)]
        ans = 0
        while q:
            temp = q
            q = []

            for x, y, e, l in temp:
                if l == (1 << cnt_l) - 1:
                    return ans

                if e == 0:
                    continue

                for dx, dy in DIRS:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] != 'X':
                        nx_e = energy if grid[nx][ny] == 'R' else e - 1
                        new_mask = l | mask_id[nx][ny]
                        if (nx, ny, nx_e, new_mask) not in visited:
                            visited.add((nx, ny, nx_e, new_mask))
                            q.append((nx, ny, nx_e, new_mask))

            ans += 1

        return -1


class Solution:
    def minMoves(self, grid: List[str], energy: int) -> int:
        DIRS = (1, 0), (0, 1), (-1, 0), (0, -1)
        m, n = len(grid), len(grid[0])

        mask_id = [[0] * n for _ in range(m)]
        sx = sy = -1
        cnt_l = 0
        for i, row in enumerate(grid):
            for j, ch in enumerate(row):
                if ch == 'L':
                    mask_id[i][j] = 1 << cnt_l
                    cnt_l += 1
                elif ch == 'S':
                    sx, sy = i, j

        max_energy = [[[-1] * (1 << cnt_l) for _ in range(n)] for _ in range(m)]
        max_energy[sx][sy][0] = energy

        q = [(sx, sy, energy, 0)]
        ans = 0
        while q:
            temp = q
            q = []

            for x, y, e, l in temp:
                if l == (1 << cnt_l) - 1:
                    return ans

                if e == 0:
                    continue

                for dx, dy in DIRS:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] != 'X':
                        nx_e = energy if grid[nx][ny] == 'R' else e - 1
                        new_mask = l | mask_id[nx][ny]
                        if nx_e > max_energy[nx][ny][new_mask]:
                            max_energy[nx][ny][new_mask] = nx_e
                            q.append((nx, ny, nx_e, new_mask))

            ans += 1

        return -1