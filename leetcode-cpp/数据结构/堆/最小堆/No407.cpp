#include <vector>
#include <tuple>
#include <queue>
#include <functional>
#include <algorithm>

using namespace std;

class Solution {

    using T = tuple<int, int, int>;
    static constexpr int DIR[4][2] = {{1, 0}, {0, 1}, {-1, 0}, {0, -1}};

public:
    int trapRainWater(vector<vector<int>>& heightMap) {
        int m = heightMap.size(), n = heightMap[0].size();

        priority_queue<T, vector<T>, greater<T>> hq;

        for (int i = 0; i < m; i++) {
            hq.emplace(heightMap[i][0], i, 0);
            hq.emplace(heightMap[i][n - 1], i, n - 1);
            heightMap[i][0] = heightMap[i][n - 1] = -1;
        }
        for (int j = 0; j < n; j++) {
            hq.emplace(heightMap[0][j], 0, j);
            hq.emplace(heightMap[m - 1][j], m - 1, j);
            heightMap[0][j] = heightMap[m - 1][j] = -1;
        }

        int ans = 0;

        while (!hq.empty()) {
            auto [min_height, x, y] = hq.top();
            hq.pop();

            for (auto& d: DIR) {
                int nx = x + d[0], ny = y + d[1];

                if (nx < 0 || nx >= m || ny < 0 || ny >= n || heightMap[nx][ny] < 0) continue;

                ans += max(min_height - heightMap[nx][ny], 0);
                hq.emplace(max(min_height, heightMap[nx][ny]), nx, ny);
                heightMap[nx][ny] = -1;
            }
        }
        
        return ans;
    }
};