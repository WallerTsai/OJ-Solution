#include <bits/stdc++.h>
using namespace std;


class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        int n = nums.size();
        long long suf = accumulate(nums.begin(), nums.end(), 0LL);
        long long pre = 0, diff = LLONG_MAX;
        int ans = 0;

        for (int i = 0; i < n; i++) {
            pre += nums[i];
            suf -= nums[i];

            long long d = abs(
                    pre / (i + 1) -
                    (i < n - 1 ? suf / (n - i - 1) : 0)
                );
            if (d < diff) {
                diff = d;
                ans = i;
            }

            if (d == 0) break;
        }

        return ans;

    }
};





