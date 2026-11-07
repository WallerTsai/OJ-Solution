#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> assignTasks(vector<int>& servers, vector<int>& tasks) {
        
        priority_queue<pair<int,int>, vector<pair<int,int>>, greater<>> idle;
        priority_queue<pair<int,int>, vector<pair<int,int>>, greater<>> busy;

        for (int i = 0; i < (int)servers.size(); i++) idle.emplace(servers[i], i);

        int n = tasks.size();
        vector<int> res(n, -1);
        long long cur = 0;

        for (int i = 0; i < n; i++) {
            cur = max(cur, (long long)i);

            while (!busy.empty() && busy.top().first <= cur) {
                auto [_, id] = busy.top();
                busy.pop();
                idle.emplace(servers[id], id);
            }

            if (idle.empty()) {
                cur = busy.top().first;
                while (!busy.empty() && busy.top().first <= cur) {
                    auto [_, id] = busy.top();
                    busy.pop();
                    idle.emplace(servers[id], id);
                }
            }

            auto [_, id] = idle.top();
            idle.pop();
            busy.emplace(cur + tasks[i], id);
            res[i] = id;
        }

        return res;
    }
};