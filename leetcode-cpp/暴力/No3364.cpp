#include<bits/stdc++.h>
using namespace std;


class Solution {
public:
    int minimumSumSubarray(vector<int>& nums, int l, int r) {
        int n = nums.size();
        int ans = INT_MAX;

        for (int i = 0; i <= n - l; i++) {
            int cur = 0;
            for (int j = i; j < min(n, i + r); j++) {
                cur += nums[j];
                if (cur > 0 && j - i + 1 >= l) ans = min(ans, cur);
            }
        }

        return ans == INT_MAX ? -1 : ans;
    }
};