#include <vector>
#include <queue>
using namespace std;

class Solution {
public:
    int closedIsland(vector<vector<int>>& grid) {
        constexpr int DIR[4][2] = {
            {1, 0}, {0, 1}, {-1, 0}, {0, -1}
        };
        
        int m = grid.size(), n = grid[0].size();
        queue<pair<int, int>> q;
        int ans = 0;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++){
                if (grid[i][j] == 1) continue;

                grid[i][j] = 1;
                q.emplace(i, j);
                bool closed = true;

                while (!q.empty()) {
                    auto [x, y] = q.front();
                    q.pop();
                    if (x == 0 || x == m - 1 || y == 0 || y == n - 1) {
                        closed = false;
                    };

                    for (const auto& [dx, dy] : DIR) {
                        int nx = x + dx, ny = y + dy;
                        if (nx < 0 || nx >= m || ny < 0 || ny >= n) continue;
                        if (grid[nx][ny] == 1) continue;
                        grid[nx][ny] = 1;
                        q.emplace(nx, ny);
                    };
                }
                ans += closed;
            };
        };

        return ans;

    };
};



class Solution {
    int m, n;

    bool dfs(vector<vector<int>>& grid, int x, int y) {
        if (x < 0 || x >= m || y < 0 || y >= n) return false;
        if (grid[x][y] == 1) return true;
        grid[x][y] = 1;

        bool up = dfs(grid, x - 1, y);
        bool down = dfs(grid, x + 1, y);
        bool left = dfs(grid, x, y - 1);
        bool right = dfs(grid, x, y + 1);
        return up && down && left && right;
    }

public:
    int closedIsland(vector<vector<int>>& grid) {
        m = grid.size();
        n = grid[0].size();

        int ans = 0;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 0 && dfs(grid, i, j)) ans++;
            }
        }
        return ans;
    }
};