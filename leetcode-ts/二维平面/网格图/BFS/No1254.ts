function closedIsland(grid: number[][]): number {
    const m = grid.length, n = grid[0].length;
    
    const DIR: [number, number][] = [
        [1, 0], [0, 1], [-1, 0], [0, -1]
    ];

    function bfs(x: number, y: number): boolean {
        grid[x][y] = 1;
        let closed = x > 0 && x < m - 1 && y > 0 && y < n - 1;

        for (const [dx, dy] of DIR) {
            const nx = x + dx, ny = y + dy;

            if (nx < 0 || nx >= m || ny < 0 || ny >= n) continue;

            if (grid[nx][ny] === 0 && !bfs(nx, ny)) closed = false;
        }

        return closed;
    };

    let ans = 0;
    for (let x = 0; x < m; x++) {
        for (let y = 0; y < n; y++) {
            if (grid[x][y] === 0 && bfs(x, y)) ans++;
        };
    };

    return ans;
};