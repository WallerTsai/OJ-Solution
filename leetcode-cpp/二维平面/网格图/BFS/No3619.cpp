#include <vector>
#include <deque>
using namespace std;

class Solution {
public:
    int countIslands(vector<vector<int>>& grid, int k) {
        int n = grid.size(), m = grid[0].size();
        const int DIR[4][2] = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};

        auto bfs = [&](int i, int j) -> long long {
            long long res = grid[i][j];
            deque<pair<int, int>> queue;
            queue.push_back({i, j});
            grid[i][j] = 0;

            while (!queue.empty()) {
                auto [x, y] = queue.front();
                queue.pop_front();
                for (auto& d : DIR) {
                    int nx = x + d[0], ny = y + d[1];
                    if (nx >= 0 && nx < n && ny >= 0 && ny < m && grid[nx][ny]) {
                        queue.push_back({nx, ny});
                        res += grid[nx][ny];
                        grid[nx][ny] = 0;
                    }
                }
            }

            return res;
        };

        int ans = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (grid[i][j]) {
                    long long count = bfs(i, j);
                    if (count % k == 0) ans++;
                }
            }
        }

        return ans;
    }
};