function minCost(grid: number[][]): number {
    const m = grid.length, n = grid[0].length;
    let ans = Infinity;

    const visited = new Set<string>();
    const dfs = (i: number, j: number, x: number): void => {

        if (ans === 0) return;

        const k = `${i}-${j}-${x}`;
        if (visited.has(k)) return;
        if (i < 0 ||  j < 0) return;

        visited.add(k);
        x ^= grid[i][j];
        if (i === 0 && j === 0) {
            ans = Math.min(ans, x);
            return;
        }

        dfs(i - 1, j, x);
        dfs(i, j - 1, x);

    };

    dfs(m - 1, n - 1, 0);
    return ans;

};