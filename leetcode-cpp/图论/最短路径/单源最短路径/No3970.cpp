#include <bits/stdc++.h>
using namespace std;

class Solution {

    using T = tuple<int, int, int>;

public:
    int shortestPath(int n, vector<vector<int>>& edges, string labels, int k) {
        vector<vector<pair<int, int>>> g(n);
        for (auto& e: edges) {
            g[e[0]].push_back({e[1], e[2]});
        }

        vector<int> mn(n, k + 1);

        priority_queue<T, vector<T>, greater<T>> hq;
        hq.emplace(0, 1, 0);

        while (!hq.empty()) {
            auto [d, cnt, u] = hq.top();
            hq.pop();

            if (u == n - 1) return d;
            if (cnt >= mn[u]) continue;

            mn[u] = cnt;
            for (auto& [v, w] : g[u]) {
                int nx_cnt = (labels[v] != labels[u]) ? 1 : cnt + 1;
                if (nx_cnt < mn[v]) hq.emplace(d + w, nx_cnt, v);
            }
        }
        
        return -1;

    }
};