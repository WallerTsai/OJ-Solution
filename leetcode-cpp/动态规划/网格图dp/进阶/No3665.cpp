#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int uniquePaths(vector<vector<int>>& grid) {
        const int MOD = 1'000'000'007;
        int m = grid.size(), n = grid[0].size();

        // dp[i][j][0]：从左边进入 (i,j)
        // dp[i][j][1]：从上面进入 (i,j)

        vector<vector<array<int, 2>>> dp(m + 1, vector<array<int, 2>>(n + 1));
        dp[0][0][0] = 1;
        dp[0][0][1] = 0;
    
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++){
                if (grid[i][j] == 1) {
                    dp[i][j + 1][0] = dp[i][j][1];
                    dp[i + 1][j][1] = dp[i][j][0];
                } else {
                    int total = dp[i][j][0] + dp[i][j][1];
                    dp[i][j + 1][0] = dp[i + 1][j][1] = total % MOD;
                }
            }
        }
        
        return (dp[m - 1][n - 1][0] + dp[m - 1][n - 1][1]) % MOD;

    }
};