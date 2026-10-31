#include <bits/stdc++.h>
using namespace std;


class Solution {
public:
    int minMoves(vector<int>& nums) {
        return reduce(nums.begin(), nums.end(), 0LL) - 1LL * ranges::min(nums) * nums.size();
    }
};