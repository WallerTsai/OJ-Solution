#include <bits/stdc++.h>
using namespace std;


class Solution {
public:
    int numOfSubarrays(vector<int>& arr) {
        const int MOD = 1'000'000'007;
        int n = arr.size();

        int pre = 0, odd = 0;
        for (int x : arr) {
            pre += x;
            if (pre & 1) odd++;
        }

        return (int)(1LL * odd * (n - odd + 1) % MOD);
    }
};