function uniquePaths(grid: number[][]): number {
    const MOD = 1_000_000_007;
    const m = grid.length, n = grid[0].length;

    // dp[i][j][0]：从左边进入 (i,j)
    // dp[i][j][1]：从上面进入 (i,j)
    const dp: number[][][] = Array.from({ length: m + 1}, () => 
        Array.from({ length: n + 1 }, () => [0, 0] as number[]));

    dp[0][0][0] = 1;
    dp[0][0][1] = 0;

    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (grid[i][j] === 1) {
                dp[i][j + 1][0] = dp[i][j][1];
                dp[i + 1][j][1] = dp[i][j][0];
            } else {
                const total = dp[i][j][0] + dp[i][j][1];
                dp[i][j + 1][0] = dp[i + 1][j][1] = total % MOD;
            }
        }
    }

    return (dp[m - 1][n - 1][0] + dp[m - 1][n - 1][1]) % MOD;

};