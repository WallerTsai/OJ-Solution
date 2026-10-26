function countIslands(grid: number[][], k: number): number {
    const m = grid.length, n = grid[0].length;
    const DIR = [[1, 0], [0, 1], [-1, 0], [0, -1]]

    const bfs = (i: number, j: number): number => {
        let res = grid[i][j];
        const queue: [number, number][] = [[i, j]];
        
        grid[i][j] = 0;

        while (queue.length) {
            const [x, y] = queue.shift()!;
            for (const [dx, dy] of DIR) {
                const nx = x + dx, ny = y + dy;
                if (nx >= 0 && nx < m && ny >= 0 && ny < n && grid[nx][ny]) {
                    queue.push([nx, ny]);
                    res += grid[nx][ny];
                    grid[nx][ny] = 0
                };
            };
        };
    
        return res;
    };

    let ans = 0;

    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (grid[i][j]) {
                const count = bfs(i, j);
                if (count % k === 0) ans++;
            };
        };
    };

    return ans;

};