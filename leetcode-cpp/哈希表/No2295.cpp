#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        unordered_map<int, int> mapping;
        int m = operations.size();
        for (int i = m - 1; i >= 0; i--) {
            int u = operations[i][0];
            int v = operations[i][1];
            mapping[u] = mapping.count(v) ? mapping[v] : v;
        }

        for (int& x: nums) {
            if (mapping.count(x)) x = mapping[x]; 
        }

        return nums;
    }
};