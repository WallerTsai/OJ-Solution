#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxSelectedElements(vector<int>& nums) {
        ranges::sort(nums);
        unordered_map<int, int> d;
        for (int x : nums) {
            d[x + 1] = d[x] + 1;
            d[x] = d[x - 1] + 1;
        }

        return ranges::max(d | views::values);
    }
};